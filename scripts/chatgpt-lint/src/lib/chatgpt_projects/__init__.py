"""ChatGPT Projects validation library (all 7 ``PROJ-*`` rules).

Contains zero Click imports and exposes deterministic read-only validators for
``projects/<project>/`` directories.
"""

from .discovery import discover_project_dirs as discover_project_dirs
from .discovery import format_display_path as format_display_path
from .models import DEFAULT_CHUNK_OVERLAP as DEFAULT_CHUNK_OVERLAP
from .models import DEFAULT_CHUNK_SIZE as DEFAULT_CHUNK_SIZE
from .models import DEFAULT_MAX_MAIN_CHARS as DEFAULT_MAX_MAIN_CHARS
from .models import DEFAULT_MAX_NEGATION_DENSITY as DEFAULT_MAX_NEGATION_DENSITY
from .models import DEFAULT_MIN_NEGATION_COUNT as DEFAULT_MIN_NEGATION_COUNT
from .models import DEFAULT_NGRAM_SIZE as DEFAULT_NGRAM_SIZE
from .models import MAIN_WARN_RATIO as MAIN_WARN_RATIO
from .models import PLAN_CAP_WARN_RATIO as PLAN_CAP_WARN_RATIO
from .models import PLAN_FILE_CAPS as PLAN_FILE_CAPS
from .models import PlanTier as PlanTier
from .models import ProjectCheckConfig as ProjectCheckConfig
from .models import ProjectDiscoveryError as ProjectDiscoveryError
from .models import ProjectDocument as ProjectDocument
from .quality_rules import RULE_BUDGET as RULE_BUDGET
from .quality_rules import RULE_CHUNK as RULE_CHUNK
from .quality_rules import RULE_CRAFT as RULE_CRAFT
from .quality_rules import check_budgets as check_budgets
from .quality_rules import check_chunk_boundaries as check_chunk_boundaries
from .quality_rules import check_craft as check_craft
from .structure_rules import RULE_LAYOUT as RULE_LAYOUT
from .structure_rules import RULE_REF as RULE_REF
from .structure_rules import RULE_ROUTE as RULE_ROUTE
from .structure_rules import RULE_TPL as RULE_TPL
from .structure_rules import check_layout as check_layout
from .structure_rules import check_routing as check_routing
from .structure_rules import check_sibling_refs as check_sibling_refs
from .structure_rules import check_templates as check_templates
from .validator import validate_project as validate_project
from .validator import validate_projects as validate_projects

__all__ = [
    "DEFAULT_CHUNK_OVERLAP",
    "DEFAULT_CHUNK_SIZE",
    "DEFAULT_MAX_MAIN_CHARS",
    "DEFAULT_MAX_NEGATION_DENSITY",
    "DEFAULT_MIN_NEGATION_COUNT",
    "DEFAULT_NGRAM_SIZE",
    "MAIN_WARN_RATIO",
    "PLAN_CAP_WARN_RATIO",
    "PLAN_FILE_CAPS",
    "RULE_BUDGET",
    "RULE_CHUNK",
    "RULE_CRAFT",
    "RULE_LAYOUT",
    "RULE_REF",
    "RULE_ROUTE",
    "RULE_TPL",
    "PlanTier",
    "ProjectCheckConfig",
    "ProjectDiscoveryError",
    "ProjectDocument",
    "check_budgets",
    "check_chunk_boundaries",
    "check_craft",
    "check_layout",
    "check_routing",
    "check_sibling_refs",
    "check_templates",
    "discover_project_dirs",
    "format_display_path",
    "validate_project",
    "validate_projects",
]
