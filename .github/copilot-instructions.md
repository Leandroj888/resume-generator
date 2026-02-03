# Copilot Instructions for Curriculo PDF Generator

## Project Overview
**Curriculo** is a declarative PDF resume generator that generates ATS-safe resumes from YAML configuration files. The architecture strictly separates **data** (resume content), **layout/templates** (YAML configurations), and **rendering** (ReportLab PDF generation) to enable reusability across multiple languages, tech stacks, and profiles without hardcoding.

## Architecture Layers

### 1. **Presentation Layer** (`presentation/`)
- **Streamlit UI** (`app.py`) for web-based editing and preview
- **Session State** (`state.py`) manages editor state (current file, content, console logs)
- **Components**: Editor, Preview, Console with live YAML validation
- **Data Flow**: Editor saves to storage → Preview triggers regeneration → PDF preview rendered

### 2. **Infrastructure Layer** (`infrastructure/`)

#### **Application Services** (`application/`)
- **Data Pipeline**: `handler_yaml.py` → merges common/specific/topic YAML
- **Rendering**: `render.py` uses ReportLab to build PDF story (sections, headers, tables)
- **Image Processing**: `process_image.py` handles profile picture resizing
- **Factory Pattern**: `controllers/factory.py` orchestrates full generation (`Factory.all()`)

#### **File Storage Services** (`file_storage/`)
- **YAML Loader**: Safe parsing with `yaml.safe_load` (no eval/exec)
- **Config Management**: Merges picture, styles, templates, system configs
- **Topic/Specialization Structure**:
  - `topics/{lang}.yml` - Section names per language
  - `content/{lang}_common.yml` - Shared resume data
  - `content/{lang}_{stack}.yml` - Stack-specific overrides (Java, Python, etc.)
- **Storage Guards**: `ALLOWED_DIRS` restricts writes to safe directories; file deletion blocked for `example_*` and `configs/`

#### **i18n/Translator** (`i18n/`)
- **Provider Pattern**: `TranslatorProvider` caches translation objects by language
- **Babel Integration**: Uses `.mo` compiled message files in `locales/`
- **Parameterized Strings**: `t.translate("key", param=value)` supports placeholder substitution

### 3. **Data & Configuration**
- **Resume Data**: `storage/content/` - YAML files with name, skills, experience, education
- **Config Files**: `storage/configs/` - styles.yml, picture.yml, others.yml (system config)
- **Templates**: `storage/templates/default.yml` - defines PDF section patterns with placeholders
- **Language Labels**: `storage/topics/{lang}.yml` - translatable section titles

## Critical Patterns

### Template & Rendering Pattern
**Files**: `storage/templates/default.yml`, `filters.py`, `render.py`

Templates use declarative patterns with Jinja-like syntax:
```yaml
pattern: "<b>{{label}}:</b> {{items|join(', ')}}<br/>"
style: "Normal"
```

**Filter System** (`filters.py`):
- `|join(sep)` - Join list with separator
- `|map(template)` - Transform list items using `{}` placeholder
- `|prefix(p)`, `|suffix(s)` - Add prefix/suffix to list items

**Rendering Flow**: Pattern → Data substitution → Filters applied → ReportLab Paragraph

### YAML Merge Strategy (`handler_yaml.py`)
1. Load `{lang}_common.yml` (base resume data)
2. Load `{lang}_{stack}.yml` (specialization overrides)
3. Load `topics/{lang}.yml` (section metadata)
4. Deep merge: specific overwrites common; topic wraps in `data["topic"]`
5. Result: One dict per language/stack combination

### Factory + Controller Pattern
- **Factory Classes** call static service methods (deferred to avoid circular imports)
- **Controllers** are thin wrappers in `file_storage/controllers/` (e.g., `Util.normalize_name()`)
- **Services** contain actual logic in `file_storage/services/`
- **Example**: `Util.delete()` → checks `ALLOWED_DIRS` + blocks `configs/` deletions

## Workflows

### Generating PDFs
```bash
# Direct execution
python infrastructure/start.py

# Via Streamlit UI
streamlit run presentation/app.py
```

**Process**: `Factory.all()` → image processing → load all YAML → merge for each lang/stack → `render.py` builds PDF → save to `processed/`

### Running Tests
```bash
pytest --cov=infrastructure --cov=presentation
```

**Test Structure**: 
- Unit tests mock YAML loading and filters (`tests/utils/`)
- Mocking used heavily because file I/O and config loading are expensive

### Development Workflow
1. Edit YAML files in `storage/` directly or via Streamlit UI
2. UI saves changes → triggers session state update
3. Preview auto-regenerates PDFs
4. Generated PDFs in `processed/` visible in Preview pane

## Key Files by Purpose

| Purpose | Files |
|---------|-------|
| **Entry Point** | `infrastructure/start.py`, `presentation/app.py` |
| **Rendering Engine** | `infrastructure/application/services/render.py`, `filters.py` |
| **Data Loading** | `infrastructure/application/services/handler_yaml.py`, `services/yaml.py` |
| **Config Merging** | `infrastructure/file_storage/services/config.py` |
| **i18n** | `infrastructure/i18n/services/translator.py`, `controllers/translator.py` |
| **UI State** | `presentation/state.py` |
| **Path Utilities** | `infrastructure/file_storage/services/util.py` |

## Common Gotchas & Conventions

1. **YAML Encoding**: Always use `encoding="utf-8"` in file operations; Unicode in resume data required
2. **Normalization**: Names normalized via `normalize_name()` (ASCII-only, lowercase, spaces→underscores)
3. **Safe Deletions**: `delete()` refuses to remove `configs/` and `example_*` files to prevent accidents
4. **No Direct Eval**: Templates use safe regex-based filter system; never use `eval()` or `exec()`
5. **Provider Caching**: `ConfigProvider` and `TranslatorProvider` cache loaded objects; call `.delete()` when language/config changes
6. **Streamlit State**: All session variables initialized in `init_state()` to avoid missing key errors
7. **Path Import**: Many files append parent directory to `sys.path` to support root imports

## Adding New Features

- **New Resume Section**: Create template in `storage/templates/default.yml`, add data to content YAML
- **New Language**: Add `{lang}.yml` in `topics/`, `{lang}_common.yml` in `content/`, compile translations
- **New Tech Stack**: Add `{lang}_{stack}.yml` in `content/` (will auto-generate on next run)
- **New Filter**: Add to `FILTERS` dict in `filters.py` following `lambda v, args: ...` signature
