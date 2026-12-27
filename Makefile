.DEFAULT_GOAL := help

UV ?= uv
LINT_PROJECT := scripts/chatgpt-lint
SKILLS_DIR := skills
PROJECTS_DIR := projects
DIST_DIR ?= dist
SKILL ?=

.PHONY: help zip check check-projects check-skills test clean

help: ## Show available targets
	@printf "Targets:\n"
	@printf "  make zip [SKILL=<name>] [DIST_DIR=dist]  Validate (--strict) and zip skill(s) into dist/\n"
	@printf "  make check                               Validate all projects and skills (--strict)\n"
	@printf "  make check-projects                      Validate all ChatGPT Projects\n"
	@printf "  make check-skills                        Validate all Global ChatGPT Skills (--strict)\n"
	@printf "  make test                                Run scripts/chatgpt-lint pytest suite\n"
	@printf "  make clean [DIST_DIR=dist]               Remove generated zip output directory\n"

zip: ## Validate (--strict) and package Global ChatGPT Skill(s) into .zip archives
	@if [ -n "$(SKILL)" ]; then \
		$(UV) run --project $(LINT_PROJECT) chatgpt-skill-zip "$(SKILLS_DIR)/$(SKILL)" -o "$(DIST_DIR)" --strict; \
	else \
		$(UV) run --project $(LINT_PROJECT) chatgpt-skill-zip "$(SKILLS_DIR)" -o "$(DIST_DIR)" --strict; \
	fi

check: check-projects check-skills ## Validate all ChatGPT Projects and Global Skills

check-projects: ## Validate all ChatGPT Projects
	$(UV) run --project $(LINT_PROJECT) chatgpt-project-check "$(PROJECTS_DIR)/"

check-skills: ## Validate all Global ChatGPT Skills (--strict)
	$(UV) run --project $(LINT_PROJECT) chatgpt-skill-check --strict "$(SKILLS_DIR)/"

test: ## Run the scripts/chatgpt-lint test suite
	$(UV) run --directory $(LINT_PROJECT) pytest -q

clean: ## Remove generated .zip output directory
	@case "$(DIST_DIR)" in \
		""|"/"|"."|".."|*../*|*/..) \
			printf "Refusing to remove unsafe DIST_DIR='%s'\n" "$(DIST_DIR)" >&2; \
			exit 1 ;; \
	esac
	rm -rf -- "$(DIST_DIR)"
