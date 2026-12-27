"""Global ChatGPT Skills validation library (all 6 ``SKILL-*`` rules).

Contains zero Click imports and exposes deterministic read-only validators for
repo-root ``skills/<name>/`` Global ChatGPT Skill bundles.
"""

from .discovery import discover_skill_dirs as discover_skill_dirs
from .discovery import format_display_path as format_display_path
from .metadata_rules import RULE_FRONTMATTER as RULE_FRONTMATTER
from .metadata_rules import RULE_SIZE as RULE_SIZE
from .metadata_rules import check_frontmatter as check_frontmatter
from .metadata_rules import check_skill_size as check_skill_size
from .models import DEFAULT_MAX_SKILL_LINES as DEFAULT_MAX_SKILL_LINES
from .models import MAX_SHORT_DESCRIPTION_CHARS as MAX_SHORT_DESCRIPTION_CHARS
from .models import MAX_SKILL_COMPATIBILITY_CHARS as MAX_SKILL_COMPATIBILITY_CHARS
from .models import MAX_SKILL_DESCRIPTION_CHARS as MAX_SKILL_DESCRIPTION_CHARS
from .models import MAX_SKILL_NAME_CHARS as MAX_SKILL_NAME_CHARS
from .models import MIN_SHORT_DESCRIPTION_CHARS as MIN_SHORT_DESCRIPTION_CHARS
from .models import ScriptFile as ScriptFile
from .models import SkillCheckConfig as SkillCheckConfig
from .models import SkillDiscoveryError as SkillDiscoveryError
from .models import SkillDocument as SkillDocument
from .openai_yaml_rules import RULE_OPENAI_YAML as RULE_OPENAI_YAML
from .openai_yaml_rules import check_openai_yaml as check_openai_yaml
from .security_rules import RULE_SECURITY as RULE_SECURITY
from .security_rules import check_skill_security as check_skill_security
from .structure_rules import RULE_LINK as RULE_LINK
from .structure_rules import RULE_SCRIPT as RULE_SCRIPT
from .structure_rules import check_skill_links as check_skill_links
from .structure_rules import check_skill_scripts as check_skill_scripts
from .validator import validate_skill as validate_skill
from .validator import validate_skills as validate_skills

__all__ = [
    "DEFAULT_MAX_SKILL_LINES",
    "MAX_SHORT_DESCRIPTION_CHARS",
    "MAX_SKILL_COMPATIBILITY_CHARS",
    "MAX_SKILL_DESCRIPTION_CHARS",
    "MAX_SKILL_NAME_CHARS",
    "MIN_SHORT_DESCRIPTION_CHARS",
    "RULE_FRONTMATTER",
    "RULE_LINK",
    "RULE_OPENAI_YAML",
    "RULE_SCRIPT",
    "RULE_SECURITY",
    "RULE_SIZE",
    "ScriptFile",
    "SkillCheckConfig",
    "SkillDiscoveryError",
    "SkillDocument",
    "check_frontmatter",
    "check_openai_yaml",
    "check_skill_links",
    "check_skill_scripts",
    "check_skill_security",
    "check_skill_size",
    "discover_skill_dirs",
    "format_display_path",
    "validate_skill",
    "validate_skills",
]
