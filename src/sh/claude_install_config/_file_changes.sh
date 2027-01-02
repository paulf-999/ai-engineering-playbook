#!/bin/bash

# Description: Copy files into the target, back up, remove and restore the ones already there, and delete old backups
# Usage: source "$(dirname "${BASH_SOURCE[0]}")/claude_install_config/_file_changes.sh",
#        from claude_install_config.sh, once _paths.sh sets the paths and inputs these functions read

#=======================================================================
# Variables
#=======================================================================

# how many upgrade folders, and how many holding only settings.json besides the oldest, prune_backups keeps
BACKUPS_KEPT=5
# matches the whole date that ends a backup folder's name, so a prefix can't match another kind of backup
BACKUP_DATE_GLOB="[0-9][0-9][0-9][0-9]_[0-9][0-9]_[0-9][0-9]_[0-9][0-9][0-9][0-9][0-9][0-9]"

#=======================================================================
# Functions
#=======================================================================

# Install the selected files, then remove the ones the repo no longer has, and move skills' data
update_files() {
    install_files
    remove_old_files
    move_skill_data
}

# Print "move" or "leave", the old path and the new one for each skill's data at an old place, leaving any whose new place
# exists or is taken by an earlier row, so nothing is overwritten
skill_data_moves() {
    local old new action taken=" "
    while read -r old new; do
        [[ -e "${TARGET_DIR}/${old}" ]] || continue
        # without preferences nothing reads the TODO list, so a TODO.md there is the user's own
        [[ "${old}" == TODO.md && "${PREFERENCES}" != 1 ]] && continue
        action=move
        if [[ -e "${TARGET_DIR}/${new}" || "${taken}" == *" ${new} "* ]]; then action=leave; fi
        taken+="${new} "
        echo "${action} ${old} ${new}"
    done << 'EOF'
_skill_data/daily_focus _skill_data/claude_daily_focus
_daily_focus _skill_data/claude_daily_focus
_claude_kaizen _skill_data/claude_kaizen
TODO.md _skill_data/claude_daily_focus/TODO.md
EOF
}

# Move each skill's data to its new place, unless skill_data_moves says to leave it
move_skill_data() {
    local action old new moves
    # list every move before making any, since each one changes what the list would say
    moves="$(skill_data_moves)"
    while read -r action old new; do
        # checked again, since a folder moved by an earlier row can bring its own copy of a file
        [[ "${action}" == move && ! -e "${TARGET_DIR}/${new}" ]] || continue
        make_parent_folder "${TARGET_DIR}/${new}"
        mv "${TARGET_DIR}/${old}" "${TARGET_DIR}/${new}"
        log_message "${INFO}" "Moved ${old} to ${new}." false
    done <<< "${moves}"
}

# Create the folder a file path sits in, skipping mkdir when it's already there, since most files share a folder
make_parent_folder() {
    [[ -d "${1%/*}" ]] || mkdir -p "${1%/*}"
}

# Copy an installed path into a backup folder
back_up_file() {
    make_parent_folder "${1}/${2}"
    cp -p "${TARGET_DIR}/${2}" "${1}/${2}"
}

# Copy an installed path into a backup folder, then remove it from the target
back_up_and_remove() {
    back_up_file "${1}" "${2}"
    rm "${TARGET_DIR}/${2}"
}

# Succeed if an earlier install wrote the installed path
is_earlier_copy() {
    file_exists "${MANIFEST}" && grep -Fxq -- "${1}" "${MANIFEST}"
}

# Print where to back up an installed path: the upgrade folder for a copy an earlier install wrote, else the usual one
backup_dir_for() {
    if is_earlier_copy "${1}"; then
        echo "${UPGRADE_BACKUP_DIR}"
    else
        echo "${BACKUP_DIR}"
    fi
}

# Succeed if a source file is already installed as it would be now
is_up_to_date() {
    file_exists "${2}" || return 1
    # a file with no links or, in a project, pointers to rewrite is compared as it stands, with no render
    if [[ -z "${PROJECT}" ]] && ! has_links "${1}"; then
        cmp -s "${SOURCE_DIR}/${1}" "${2}"
    else
        cmp -s <(render "${1}") "${2}"
    fi
}

# Copy each file over the target, backing up any existing copy that differs, and skipping identical ones
install_files() {
    local file relative target copied=0 backed_up=0
    for file in "${SOURCE_FILES[@]}"; do
        target_path "${file}"
        relative="${TARGET_PATH}"
        target="${TARGET_DIR}/${relative}"
        is_up_to_date "${file}" "${target}" && continue
        if file_exists "${target}"; then
            back_up_file "$(backup_dir_for "${relative}")" "${relative}"
            backed_up=$((backed_up + 1))
        fi
        make_parent_folder "${target}"
        render "${file}" > "${target}"
        copied=$((copied + 1))
    done
    log_message "${INFO}" "Installed ${copied} changed file(s), backing up ${backed_up}, into ${TARGET_DIR}."
}

# Back up and remove each file the repo no longer has, then record what this install wrote
remove_old_files() {
    local file
    # each removed file is one the manifest lists, so an earlier install wrote it
    for file in "${REMOVED_FILES[@]+"${REMOVED_FILES[@]}"}"; do
        back_up_and_remove "${UPGRADE_BACKUP_DIR}" "${file}"
    done
    remove_emptied_folders
    log_message "${INFO}" "Removed ${#REMOVED_FILES[@]} file(s) an earlier install added." false
    printf '%s' "${TARGET_PATHS}" > "${MANIFEST}"
}

# Remove the folders that removing REMOVED_FILES left empty, walking up from each file, so other empty folders stay
remove_emptied_folders() {
    local file folder
    for file in "${REMOVED_FILES[@]+"${REMOVED_FILES[@]}"}"; do
        # the leading ./ lets each step trim one folder in place, without a dirname subprocess, until only . is left
        folder="./${file}"
        folder="${folder%/*}"
        # rmdir only removes an empty folder, so the walk stops at the first one that still holds something
        while [[ "${folder}" != "." ]] && rmdir "${TARGET_DIR}/${folder}" 2> /dev/null; do
            folder="${folder%/*}"
        done
    done
    return 0
}

# Print the oldest backup of an installed path, or nothing if there's none, trying a project's hashed folders before the
# unhashed ones, which could be another repo's with the same name
oldest_backup() {
    local prefix backup
    for prefix in "${BACKUP_PREFIX}" ${OLD_BACKUP_PREFIX:+"${OLD_BACKUP_PREFIX}"}; do
        # the globs expand in date order, and matching the whole date skips uninstall and upgrade backups
        for backup in "${prefix}"${BACKUP_DATE_GLOB}/"${1}"; do
            if file_exists "${backup}"; then
                echo "${backup}"
                return 0
            fi
        done
    done
}

# Back up and remove each installed file, restoring its oldest backup, which holds the user's own file,
# since an upgrade backs up the playbook's own previous version to the upgrade folder instead
uninstall_files() {
    local file original restored=0
    for file in "${REMOVED_FILES[@]}"; do
        back_up_and_remove "${BACKUP_DIR}" "${file}"
        original="$(oldest_backup "${file}")"
        if [[ -n "${original}" ]]; then
            cp -p "${original}" "${TARGET_DIR}/${file}"
            restored=$((restored + 1))
        fi
    done
    rm -f "${MANIFEST}"
    remove_emptied_folders
    log_message "${INFO}" "Removed ${#REMOVED_FILES[@]} file(s), restoring ${restored} from backups."
}

# Delete all but the newest BACKUPS_KEPT of the folders given, listed oldest first
delete_older_folders() {
    while [[ "$#" -gt "${BACKUPS_KEPT}" ]]; do
        rm -r "${1}"
        shift
    done
}

# Delete this target's older backups of two kinds that uninstall never restores: upgrade folders, and folders holding
# only settings.json, except the oldest, which may be from before the first install. Any other folder stays, since it
# may hold the user's own file
prune_backups() {
    local folder upgrades=() settings=()
    # the globs expand in date order
    for folder in "${BACKUP_PREFIX}upgrade_"${BACKUP_DATE_GLOB}; do
        if [[ -d "${folder}" ]]; then upgrades+=("${folder}"); fi
    done
    for folder in "${BACKUP_PREFIX}"${BACKUP_DATE_GLOB}; do
        if [[ -d "${folder}" && "$(ls -A "${folder}")" == settings.json ]]; then settings+=("${folder}"); fi
    done
    delete_older_folders "${upgrades[@]+"${upgrades[@]}"}"
    # bash 3.2 can count an empty slice as unset, so slice only a list long enough to prune
    if [[ "${#settings[@]}" -gt "${BACKUPS_KEPT}" ]]; then delete_older_folders "${settings[@]:1}"; fi
}
