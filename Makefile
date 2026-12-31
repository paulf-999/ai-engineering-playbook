SHELL = /bin/sh

#================================================================
# Usage
#================================================================
# make help		# list the available targets
# make all		# run deps then install, the default target the Makefile linter requires
# make deps		# install the dependencies and git hooks
# make install		# copy src/claude/ into your Claude config directory, or PROJECT=<repo>'s .claude/ folder
# make uninstall	# remove what make install added, restoring the files it replaced
# make install YES=1	# install without the typed confirmation, for provisioning scripts outside Claude Code
# make install PREFERENCES=1	# add the preferences, such as the reply format, which later installs keep
# make install PREFERENCES=0	# remove the preferences, which later installs leave out
# make test		# run the tests (pytest)
# make evals		# run the evals tagged trigger: live with claude -p, on your own login, setting up .venv on first use
# make evals BEHAVIOUR=1	# run the evals tagged behaviour: true end to end, and grade their assertions
# make evals BEHAVIOUR=1 CASE=<name>,<name>	# run only the named behaviour evals
# make evals RULES=1	# run each rule eval with and without its rule, in up to 2 stages, and say if the rule helps
# make evals RULES=1 CASE=<name>,<name>	# run only the named rule evals
# make evals README=1	# score the README with cold readers playing a new and an experienced Claude Code user
# make evals RULES=1 RUNS=<n>	# set the rule evals' runs per condition in each stage, 5 by default, or the README evals' readers per persona, 4
# make architecture_review TARGET=<path>	# review a repo, folder or file blind with three cold readers, printing ranked findings
# make architecture_review TARGET=<path> OUT=<file>	# write the review's report to a file
# make context_cost	# rewrite maintenance/context_cost.md from src/claude/
# make list_plans	# list your saved plans by status, flagging misfiled and stale ones
# make clean_plans	# file saved plans by status and month, and archive old scratch plans and drafts, after a preview
# make clean		# delete the pytest, ruff and Python caches

#=======================================================================
# Variables
#=======================================================================
.EXPORT_ALL_VARIABLES:

# ANSI colour codes for the target messages: green, then reset
INFO := \033[0;32m
COLOUR_OFF := \033[0m

# the virtualenv make evals and make install run in, each adding only the package it needs on first use, so nobody needs
# make deps first
EVALS_VENV ?= .venv
# the eval runner make evals picks: the trigger evals, or the rule, behaviour or README evals when RULES=1, BEHAVIOUR=1 or README=1 is set
EVAL_RUNNER := $(or $(RULES:%=rule),$(BEHAVIOUR:%=behaviour),$(README:%=readme),trigger)

#=======================================================================
# Targets
#=======================================================================
all:
	@echo "${INFO}\nCalled makefile target 'all'. Run deps, then install.${COLOUR_OFF}\n"
	@$(MAKE) --no-print-directory deps
	@$(MAKE) --no-print-directory install

help:
	@echo "${INFO}\nCalled makefile target 'help'. List the available targets.${COLOUR_OFF}\n"
	@sed -n 's/^# make /make /p' Makefile

deps:
	@echo "${INFO}\nCalled makefile target 'deps'. Download any required libraries.${COLOUR_OFF}\n"
	@test -n "$$VIRTUAL_ENV" || { echo "Activate the virtualenv first: see docs/guides/virtualenv_setup.md"; exit 1; }
	@python -m pip install -r requirements.txt
	@python -m pre_commit install

$(EVALS_VENV)/.install_ready: requirements.txt
	@echo "${INFO}\nCalled makefile target '$@'. Add Jinja to the virtualenv.${COLOUR_OFF}\n"
	@test -x $(EVALS_VENV)/bin/python || python3 -m venv $(EVALS_VENV)
	@$(EVALS_VENV)/bin/python -m pip install --quiet --disable-pip-version-check "$$(grep -i '^jinja2==' requirements.txt | cut -d' ' -f1)"
	@touch $@

install: $(EVALS_VENV)/.install_ready
	@echo "${INFO}\nCalled makefile target 'install'. Copy the Claude config into $${PROJECT:+$$PROJECT/.claude}$$([ -n "$${PROJECT:-}" ] || echo "$${CLAUDE_CONFIG_DIR:-$$HOME/.claude}").${COLOUR_OFF}\n"
	@RENDER_PYTHON="$(EVALS_VENV)/bin/python" bash src/sh/claude_install_config.sh

uninstall:
	@echo "${INFO}\nCalled makefile target 'uninstall'. Remove the Claude config that make install added.${COLOUR_OFF}\n"
	@UNINSTALL=1 bash src/sh/claude_install_config.sh

context_cost:
	@echo "${INFO}\nCalled makefile target 'context_cost'. Rewrite maintenance/context_cost.md from src/claude/.${COLOUR_OFF}\n"
	@bash src/sh/claude_report_context_cost.sh

# with no active virtualenv, use the main checkout's .venv, which its git worktrees share
test:
	@echo "${INFO}\nCalled makefile target 'test'. Perform any required tests.${COLOUR_OFF}\n"
	@has_pytest() { python -m pytest --help 2> /dev/null | grep -q -- --numprocesses; }; \
		has_pytest || PATH="$$(dirname "$$(git rev-parse --path-format=absolute --git-common-dir)")/.venv/bin:$$PATH"; \
		has_pytest || { echo "pytest or pytest-xdist is missing, and the tests need both. Run make deps first."; exit 1; }; \
		python -m pytest

$(EVALS_VENV)/.evals_ready:
	@echo "${INFO}\nCalled makefile target '$@'. Create the evals virtualenv.${COLOUR_OFF}\n"
	@test -x $(EVALS_VENV)/bin/python || python3 -m venv $(EVALS_VENV)
	@$(EVALS_VENV)/bin/python -m pip install --quiet --disable-pip-version-check "$$(grep -i '^pyyaml==' requirements.txt | cut -d' ' -f1)"
	@touch $@

evals: $(EVALS_VENV)/.evals_ready
	@echo "${INFO}\nCalled makefile target 'evals'. Run the $(EVAL_RUNNER) evals.${COLOUR_OFF}\n"
	@$(EVALS_VENV)/bin/python src/py/claude_run_$(EVAL_RUNNER)_evals.py

architecture_review:
	@echo "${INFO}\nCalled makefile target 'architecture_review'. Review $${TARGET:-nothing} with three cold readers.${COLOUR_OFF}\n"
	@test -n "$${TARGET:-}" || { echo "Set TARGET to the repo, folder or file to review, such as make architecture_review TARGET=../my_repo"; exit 1; }
	@python3 src/py/claude_run_architecture_review.py

list_plans:
	@echo "${INFO}\nCalled makefile target 'list_plans'. List your saved plans by status.${COLOUR_OFF}\n"
	@python3 src/py/claude_manage_plans.py list

clean_plans:
	@echo "${INFO}\nCalled makefile target 'clean_plans'. File saved plans by status and month, and archive old scratch plans and drafts.${COLOUR_OFF}\n"
	@python3 src/py/claude_manage_plans.py clean

clean:
	@echo "${INFO}\nCalled makefile target 'clean'. Delete the pytest, ruff and Python caches.${COLOUR_OFF}\n"
	@rm -rf .pytest_cache .ruff_cache
	@find src tests -name __pycache__ -type d -prune -exec rm -rf {} +

# Phony targets
.PHONY: all help deps install uninstall test clean context_cost evals architecture_review list_plans clean_plans

# .PHONY tells Make that these targets don't represent files
# This prevents conflicts with any files named "all" or "clean"
