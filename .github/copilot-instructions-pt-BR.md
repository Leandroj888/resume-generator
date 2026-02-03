# Instruções Copilot para o Gerador de Currículo em PDF

## Visão Geral do Projeto
**Curriculo** é um gerador declarativo de currículos em PDF que gera currículos seguros para ATS a partir de arquivos de configuração YAML. A arquitetura separa rigorosamente **dados** (conteúdo do currículo), **layout/templates** (configurações YAML) e **renderização** (geração de PDF com ReportLab) para permitir reutilização entre múltiplas linguagens, stacks tecnológicas e perfis sem hardcoding.

## Camadas da Arquitetura

### 1. **Camada de Apresentação** (`presentation/`)
- **UI Streamlit** (`app.py`) para edição e visualização web
- **Estado de Sessão** (`state.py`) gerencia estado do editor (arquivo atual, conteúdo, logs do console)
- **Componentes**: Editor, Preview, Console com validação YAML em tempo real
- **Fluxo de Dados**: Editor salva em storage → Preview dispara regeneração → PDF renderizado

### 2. **Camada de Infraestrutura** (`infrastructure/`)

#### **Serviços de Aplicação** (`application/`)
- **Pipeline de Dados**: `handler_yaml.py` → mescla YAML comum/específico/tópico
- **Renderização**: `render.py` usa ReportLab para construir story do PDF (seções, cabeçalhos, tabelas)
- **Processamento de Imagem**: `process_image.py` redimensiona foto de perfil
- **Padrão Factory**: `controllers/factory.py` orquestra toda geração (`Factory.all()`)

#### **Serviços de Armazenamento de Arquivos** (`file_storage/`)
- **Carregador YAML**: Análise segura com `yaml.safe_load` (sem eval/exec)
- **Gerenciamento de Configuração**: Mescla picture, styles, templates, configs do sistema
- **Estrutura Tópico/Especialização**:
  - `topics/{lang}.yml` - Nomes de seções por idioma
  - `content/{lang}_common.yml` - Dados de currículo compartilhados
  - `content/{lang}_{stack}.yml` - Sobrescrita específica da stack (Java, Python, etc.)
- **Proteção de Armazenamento**: `ALLOWED_DIRS` restringe escritas a diretórios seguros; deleção de arquivos bloqueada para `example_*` e `configs/`

#### **i18n/Tradutor** (`i18n/`)
- **Padrão Provider**: `TranslatorProvider` cacheia objetos de tradução por idioma
- **Integração Babel**: Usa arquivos `.mo` compilados em `locales/`
- **Strings Parametrizadas**: `t.translate("key", param=value)` suporta substituição de placeholder

### 3. **Dados & Configuração**
- **Dados do Currículo**: `storage/content/` - Arquivos YAML com nome, habilidades, experiência, educação
- **Arquivos de Configuração**: `storage/configs/` - styles.yml, picture.yml, others.yml (config do sistema)
- **Templates**: `storage/templates/default.yml` - Define padrões de seção PDF com placeholders
- **Rótulos de Idioma**: `storage/topics/{lang}.yml` - Títulos de seção traduzíveis

## Padrões Críticos

### Padrão de Template & Renderização
**Arquivos**: `storage/templates/default.yml`, `filters.py`, `render.py`

Templates usam padrões declarativos com sintaxe similar a Jinja:
```yaml
pattern: "<b>{{label}}:</b> {{items|join(', ')}}<br/>"
style: "Normal"
```

**Sistema de Filtros** (`filters.py`):
- `|join(sep)` - Une lista com separador
- `|map(template)` - Transforma items da lista usando placeholder `{}`
- `|prefix(p)`, `|suffix(s)` - Adiciona prefixo/sufixo aos items da lista

**Fluxo de Renderização**: Pattern → Substituição de dados → Filtros aplicados → Parágrafo ReportLab

### Estratégia de Mesclagem YAML (`handler_yaml.py`)
1. Carrega `{lang}_common.yml` (dados base do currículo)
2. Carrega `{lang}_{stack}.yml` (sobrescrita de especialização)
3. Carrega `topics/{lang}.yml` (metadados de seção)
4. Mesclagem profunda: específico sobrescreve comum; tópico envolve em `data["topic"]`
5. Resultado: Um dict por combinação de idioma/stack

### Padrão Factory + Controller
- **Classes Factory** chamam métodos de serviço estáticos (adiado para evitar imports circulares)
- **Controllers** são wrappers finos em `file_storage/controllers/` (ex: `Util.normalize_name()`)
- **Services** contêm lógica real em `file_storage/services/`
- **Exemplo**: `Util.delete()` → verifica `ALLOWED_DIRS` + bloqueia deleções em `configs/`

## Fluxos de Trabalho

### Gerando PDFs
```bash
# Execução direta
python infrastructure/start.py

# Via UI Streamlit
streamlit run presentation/app.py
```

**Processo**: `Factory.all()` → processamento de imagem → carrega todo YAML → mescla para cada lang/stack → `render.py` constrói PDF → salva em `processed/`

### Rodando Testes
```bash
pytest --cov=infrastructure --cov=presentation
```

**Estrutura de Testes**: 
- Testes unitários mockam carregamento YAML e filtros (`tests/utils/`)
- Mock usado intensivamente porque I/O de arquivo e carregamento de config são custosos

### Fluxo de Desenvolvimento
1. Edita arquivos YAML em `storage/` diretamente ou via UI Streamlit
2. UI salva mudanças → dispara atualização de estado de sessão
3. Preview auto-regenera PDFs
4. PDFs gerados em `processed/` visível no painel Preview

## Arquivos-Chave por Propósito

| Propósito | Arquivos |
|-----------|----------|
| **Ponto de Entrada** | `infrastructure/start.py`, `presentation/app.py` |
| **Motor de Renderização** | `infrastructure/application/services/render.py`, `filters.py` |
| **Carregamento de Dados** | `infrastructure/application/services/handler_yaml.py`, `services/yaml.py` |
| **Mesclagem de Configuração** | `infrastructure/file_storage/services/config.py` |
| **i18n** | `infrastructure/i18n/services/translator.py`, `controllers/translator.py` |
| **Estado da UI** | `presentation/state.py` |
| **Utilitários de Caminho** | `infrastructure/file_storage/services/util.py` |

## Armadilhas Comuns & Convenções

1. **Codificação YAML**: Sempre use `encoding="utf-8"` em operações de arquivo; Unicode em dados de currículo é necessário
2. **Normalização**: Nomes normalizados via `normalize_name()` (ASCII-only, minúsculas, espaços→underscores)
3. **Deleções Seguras**: `delete()` recusa remover arquivos em `configs/` e `example_*` para prevenir acidentes
4. **Sem Eval Direto**: Templates usam sistema de filtro seguro baseado em regex; nunca use `eval()` ou `exec()`
5. **Cache de Provider**: `ConfigProvider` e `TranslatorProvider` cacheiam objetos carregados; chame `.delete()` quando idioma/config mudam
6. **Estado Streamlit**: Todas variáveis de sessão inicializadas em `init_state()` para evitar erros de chave ausente
7. **Import de Caminho**: Muitos arquivos anexam diretório pai a `sys.path` para suportar imports da raiz

## Adicionando Novas Funcionalidades

- **Nova Seção de Currículo**: Crie template em `storage/templates/default.yml`, adicione dados a YAML de conteúdo
- **Novo Idioma**: Adicione `{lang}.yml` em `topics/`, `{lang}_common.yml` em `content/`, compile traduções
- **Nova Stack Tecnológica**: Adicione `{lang}_{stack}.yml` em `content/` (auto-gerará na próxima execução)
- **Novo Filtro**: Adicione a dict `FILTERS` em `filters.py` seguindo assinatura `lambda v, args: ...`
