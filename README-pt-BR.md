# 📄 Curriculo — Gerador de Currículos em PDF

![alt text](doc_assets/bemvindo.png)

Gerador simples de currículos em PDF, com foco em **facilidade de uso**, **personalização** e **reutilização**. Todo o conteúdo é configurado por arquivos YAML e pode ser manipulado pela interface gráfica, sem necessidade de conhecimento técnico aprofundado.

A proposta do projeto é permitir que qualquer pessoa consiga montar currículos profissionais em diferentes idiomas, com estruturas variadas, reaproveitando dados e mantendo tudo organizado — **sem editar código**.

Este projeto foi pensado para usuários leigos. Mesmo que internamente utilize arquivos YAML (formato simples de configuração), a interface gráfica orientada (no navegador) guia todo o processo e reduz a chance de erros.

---

## 🎯 Objetivo do projeto

- Criar currículos profissionais em PDF de forma simples, **sem necessidade de conhecimento técnico**
- Separar claramente **dados** (conteúdo), **layout** (estrutura/design) e **traduções**
- Permitir **múltiplos idiomas** e **especialidades** (ex: Java, Python, Frontend, etc.)
- Gerar currículos **seguros para ATS** (Sistemas de Rastreamento de Candidatos)
- Facilitar o uso por meio de **interface gráfica no navegador** — sem editar arquivos diretamente
- Permitir **reutilizar dados** para criar diferentes versões do currículo

---

## ⚡ Quick Start — gere seu primeiro currículo em 5 minutos

Este guia é para quem quer ver o currículo funcionando rapidamente, **sem entender detalhes técnicos**.

Você usará a interface gráfica, que já vem preparada com arquivos de exemplo e está pronta para uso.

### 1️⃣ Abra a aplicação

Na pasta `scripts`, execute o arquivo adequado para seu sistema:

- **Windows**: Clique 2x em `start.ps1` (ou abra Powershell nessa pasta e execute: `.\start.ps1`)
- **Linux / macOS**: No terminal: `bash scripts/start.sh`

O script:
- ✅ Cria o ambiente automaticamente
- ✅ Instala dependências necessárias
- ✅ Abre a interface gráfica no navegador (http://localhost:8501)

⏳ **Na primeira vez**: A primeira execução pode demorar ~30-60s. Isso é normal (Streamlit está inicializando).

### 2️⃣ Use o arquivo de exemplo (não crie nada ainda)

O projeto já vem com dados fictícios prontos para exploração:

- Informações de uma pessoa fictícia (John Doe)
- Uma especialidade: Python
- Um currículo PDF já gerado como exemplo

**Você NÃO precisa criar nem editar nada nesta primeira etapa.**

### 3️⃣ Visualize o currículo de exemplo

Na interface:

1. Observe o painel **esquerdo** (editor)
2. Observe o painel **direito** (visualização do PDF)
3. Se nenhum arquivo aparecer, clique em uma pasta no painel esquerdo (ex: `content`)
4. Selecione o arquivo `example_common.yml` ou similar

A pré-visualização aparecerá **imediatamente** no painel direito.

### 4️⃣ Baixe o PDF de exemplo

Com o currículo selecionado no painel direito:
- Clique no botão **📥 Download** 
- O arquivo `example_john_doe_example_python.pdf` será baixado

### 5️⃣ Pronto! 🎉 O sistema está funcionando.

Se conseguiu:
- ✅ Abrir a interface
- ✅ Visualizar o currículo
- ✅ Baixar o PDF

**Então você está pronto para criar seu próprio currículo.**

---

## ℹ️ Próximos passos

Agora que confirmou que tudo funciona, você pode:

1. **[Criar seus dados pessoais](#-passo-a-passo-para-primeiro-uso)** — substitua as informações de exemplo pelas suas
2. **[Adicionar foto](#-foto-no-currículo)** — envie sua foto de perfil
3. **[Explorar idiomas](#-idiomas-e-limitações-conhecidas)** — crie versões em inglês, espanhol, etc.
4. **[Criar especialidades](#-passo-a-passo-para-primeiro-uso)** — Java, Frontend, Data Science, etc.

⚠️ **Observação**: Os dados do currículo são armazenados em arquivos YAML (formato simples de texto). A interface gráfica apenas abre um editor desses arquivos. Alterações incorretas podem afetar o resultado, mas **seguir os exemplos existentes é suficiente** na maioria dos casos.

---

## 🧩 Como o sistema funciona (conceitos principais)

Os conceitos abaixo explicam como o sistema organiza os dados internamente. **Você não precisa memorizá-los** — basta entender a ideia geral para saber onde colocar suas informações.

### 📋 Templates (Estrutura do currículo)

Um **template** é como um "molde" que define:
- **Quais seções** aparecem no currículo (Experiência, Educação, Habilidades, etc.)
- **Como cada seção é formatada** (ordem, cores, estilos)

Exemplo: O template pode dizer "mostre habilidades em negrito, separadas por vírgulas"

**Para usuários leigos**: Você **não precisa mexer** em templates. O projeto já vem com um template pronto (`default.yml`).

---

### 🗂️ Topics (Títulos das seções)

**Topics** são os **nomes das seções** em cada idioma.

Exemplo:
- Em **inglês**: "Professional Experience", "Technical Skills", "Education"
- Em **português**: "Experiência Profissional", "Habilidades Técnicas", "Educação"

Cada idioma tem seu próprio arquivo de topics.

**Para usuários leigos**: Ao criar um novo idioma, você cria um arquivo de topics com os nomes das seções naquele idioma.

---

### 💾 Dados do currículo (seus dados pessoais)

Seus dados são separados em **dois tipos de arquivo**:

#### 📄 Common (`{idioma}_common.yml`)
Contém informações **compartilhadas** entre todas as suas especialidades:
- Nome completo
- Email, telefone
- Resumo profissional (opcional)
- Educação
- Idiomas que você fala
- Experiências profissionais (estrutura geral)

**Exemplo**: `pt_br_common.yml` (seus dados em português)

#### 🎯 Specialization (`{idioma}_{especialidade}.yml`)
Contém informações **específicas** de uma área profissional:
- Título do currículo (ex: "Python Developer", "Java Backend Engineer")
- Habilidades técnicas dessa especialidade
- Detalhes técnicos das experiências
- Cursos e certificações relevantes

**Exemplos**: 
- `pt_br_java.yml` — currículo focado em Java
- `pt_br_python.yml` — currículo focado em Python

**Por que separar?** Imagine que você é desenvolvedor Java e Python. Em vez de duplicar suas informações pessoais, você cria:
- 1 arquivo `common` com seus dados básicos
- 1 arquivo `java` com habilidades Java
- 1 arquivo `python` com habilidades Python

Resultado: **3 currículos diferentes** com dados pessoais compartilhados.

---

### 📊 Como o sistema monta o currículo final

1. **Carrega** o arquivo `common` (seus dados base)
2. **Carrega** o arquivo de specialization (ex: Java)
3. **Mescla** os dois (specialization sobrescreve o common quando há conflito)
4. **Aplica** o template (formata visualmente)
5. **Gera** o PDF final

**Para usuários leigos**: Você só precisa preencher os dados. O sistema cuida do resto automaticamente.

---

## 🖥 Interface gráfica — Como usar

A interface gráfica é a forma **mais simples e recomendada** de uso.

Ela funciona no navegador e permite criar, editar e organizar seus currículos sem editar arquivos manualmente.

### 🎛️ Ações disponíveis na interface

| Ação | O que faz | Quando usar |
|------|-----------|------------|
| <img src="presentation/assets/interface_language_pt_br.png" width="12" />  **Mudar idioma** | Alterna a interface entre português e inglês | Sempre que quiser usar em outro idioma |
| 📂 **Criar Topics** | Cria um novo arquivo de estrutura para um idioma | Antes de criar um novo idioma (ex: espanhol) |
| 📚 **Criar Especialidade** | Cria um novo arquivo de especialização (ex: Java, Python) | Quando quer um currículo focado em uma área diferente |
| 🖼️ **Adicionar Foto** | Envia uma foto de perfil | Para incluir sua foto no currículo |
| ▶️ **Gerar PDFs** | Regenera todos os currículos | Se fez mudanças e quer ver o resultado |
| 🗑️ **Deletar** | Remove o arquivo atualmente aberto | Para limpar especialidades não usadas |

⚠️ **Importante**: A edição **não possui auto-save**. Sempre clique em **Aplicar** ou **Salvar** após fazer mudanças.

---

### 👁️ Pré-visualização e download

- O **painel direito** exibe uma pré-visualização do currículo em tempo real
- Você pode **selecionar qual currículo visualizar** usando o painel esquerdo
- Clique em **📥 Download** para salvar o PDF no seu computador

---

## 📂 Estrutura de arquivos

Todos os arquivos editáveis ficam em:

```
infrastructure/file_storage/storage
```

Mesmo usando a interface gráfica, os dados são editados diretamente em arquivos YAML.
A interface facilita a edição, mas não elimina a necessidade de atenção à indentação e aos nomes dos campos.

⚠️ **Importante**: arquivos YAML são sensíveis à indentação. Utilize sempre espaços, nunca tabulação.

---

## 📸 Foto no currículo

- O uso de foto no currículo é opcional.

`config\picture.yml`:
```yaml
file: None
```

- A pasta padrão do sistema á a `\infrastructure\file_storage\storage\assets\` para usar ela em `picture.yml` deve se usar o prefixo `assets`:

```yaml
file: "assets/profile.jpeg"
```

- Porém caso queira usar outro arquivo basta mapear o local do arquivo
- Ao usar a webcam, o navegador solicitará permissão de acesso à câmera

---

## 🌐 Idiomas e limitações conhecidas

- A interface suporta múltiplos idiomas
- Algumas ações permanecem em inglês (ex: tirar foto, aplicar alterações)
- Ao mudar o idioma, alguns popups podem manter o título no idioma anterior
  - Isso é corrigido ao reiniciar a aplicação

---

## 🎓 Criando seu primeiro currículo (guia prático)

Agora que você entendeu o Quick Start e os conceitos, vamos criar seu próprio currículo do zero.

### Roteiro simples (3 passos)

#### Passo 1: Editar informações pessoais (Common)

Na interface:

1. Abra o arquivo `pt_br_common.yml` (ou `en_common.yml` para inglês)
2. Modifique:
   - `name`: seu nome completo
   - `email`: seu e-mail
   - `phone`: seu telefone
   - Seções de educação, idiomas, experiência (siga a estrutura do exemplo)
3. Clique em **Aplicar**

**Dica**: Use o exemplo como guia — siga a mesma estrutura e indentação.

#### Passo 2: Criar sua especialidade

Na interface:

1. Clique em **📚 Criar Especialidade**
2. Escolha a language (pt_br ou en)
3. Dê um nome (ex: "python", "java", "frontend")
4. Um novo arquivo será criado automaticamente

Agora edite esse novo arquivo com informações específicas:
- Título profissional
- Habilidades técnicas
- Detalhes das experiências (relacionadas a essa especialidade)
- Cursos e certificações relevantes

#### Passo 3: Gerar e baixar

1. Clique em **▶️ Gerar PDFs**
2. Seu currículo será criado automaticamente
3. Selecione-o no painel esquerdo
4. Clique em **📥 Download**

**Pronto!** Você tem seu primeiro currículo.

---

## 📝 Estrutura dos dados (para entender melhor)

Se você quer saber exatamente como preencher seus dados, observe esta estrutura:

### Exemplo de arquivo Common

```yaml
name: "Seu Nome Completo"
email: "seu.email@example.com"
phone: "+55 11 99999-9999"

education:
  - title: "Bachelor of Science in Computer Science"
    institution: "University Name"
    date: "2015 - 2019"

languages:
  - name: "Portuguese"
    level: "Native"
  - name: "English"
    level: "Fluent"

experiences:
  - id: "exp1"
    title: "Senior Developer"
    company: "Company A"
    duration: "2021 - Present"
```

### Exemplo de arquivo Specialization

```yaml
header:
  title: "Python Developer"
  subtitle: "Backend Specialist"

skills:
  - label: "Languages"
    items:
      - "Python"
      - "JavaScript"
  - label: "Frameworks"
    items:
      - "Django"
      - "FastAPI"

experiences:
  - id: "exp1"
    details:
      - "Led migration from Flask to FastAPI"
      - "Improved API performance by 40%"

courses:
  - title: "Advanced Python Design Patterns"
    provider: "Coursera"
    date: "2023"
```

**Observações**:
- O campo `id` em experiências serve para ligar as experiências base (em common) com detalhes específicos (em specialization)
- Mantenha a indentação com **espaços** (nunca use Tab)
- Textos entre aspas devem estar com `"aspas"`

### Templates

Atualmente o projeto suporta apenas o template `default`.

O template define como os dados dos arquivos YAML serão exibidos no PDF.

Exemplo simplificado de `default.yml`:

```yaml
summary:
  pattern: "{{description}}"
  style: BodyStyle

skills:
  pattern: "<b>{{label}}:</b> {{items|join(', ')}}<br/>"
  style: BodyStyle
```

Cada seção:

- Define um `pattern`
- Pode usar filtros
- Pode aplicar estilos

- Importante os nomes entre `{{name}}` deve ser o mesmo usado nos yml caso contrário o sistema não efetuara a substituição corretamente.

---

### Filtros disponíveis no template

- `join(separator)`
- `prefix(separator)`
- `suffix(separator)`
- `map('template {}')`

#### Exemplos de uso

```yaml
{{items|join(', ')}}
```

```yaml
{{items|prefix('-')|join('<br/>')}}
```

```yaml
{{items|map('• {}')|join('<br/>')}}
```

---

### Geração e localização dos PDFs

Os arquivos PDF gerados ficam em:

```
infrastructure/file_storage/storage/processed
```

Cada combinação de idioma + especialidade gera um PDF diferente.

---

### Observação sobre o mapeamento de pastas na interface

Atualmente existe uma limitação conhecida:

- Os arquivos só aparecem após clicar em uma pasta

O comportamento esperado seria abrir automaticamente, mas por enquanto recomenda-se sempre clicar na pasta desejada.

---

## 🛠️ Problemas comuns e como resolver

Esta seção reúne situações que usuários enfrentam durante o uso do sistema e soluções práticas.

### ❌ A interface gráfica demora para abrir na primeira execução

**Sintoma**: Você executou o script, mas nada acontece por 1-2 minutos.

**Causa**: Streamlit (a plataforma que roda a interface) está carregando e compilando tudo.

**Solução**:
1. Aguarde pacientemente
2. Você verá uma mensagem "Running on http://localhost:8501"
3. Abra essa URL no navegador
4. **Próximas vezes será mais rápido**

---

### ❌ O navegador não abre automaticamente

**Sintoma**: O terminal mostra "Running on..." mas o navegador não abre.

**Solução**:
1. Copie a URL do terminal (provavelmente `http://localhost:8501`)
2. Cole no endereço do navegador manualmente
3. Pressione Enter

---

### ❌ Nenhum arquivo aparece na interface gráfica

**Sintoma**: Abriu a interface, mas a lista de arquivos está vazia.

**Causa**: Limitação conhecida — os arquivos só aparecem após interagir com as pastas.

**Solução**:
1. Na aba esquerda (editor), procure por pastas
2. Clique em **content** ou outra pasta
3. Os arquivos aparecerão instantaneamente
4. Se ainda nada aparecer, clique em **Gerar PDFs** para forçar a atualização

---

### ❌ Alterações que fiz não foram salvas

**Sintoma**: Editei um arquivo, mas as mudanças não aparecem no PDF.

**Causa**: A interface **não salva automaticamente**. Você precisa clicar em um botão de salvar.

**Solução**:
1. Faça suas edições no painel esquerdo
2. **Clique em "Aplicar" ou "Salvar"** (botão visível no editor)
3. Aguarde alguns segundos
4. Clique em **Gerar PDFs** para ver o resultado

---

### ❌ Um tópico não aparece no PDF gerado

**Sintoma**: Uma seção esperada (ex: "Habilidades", "Educação") não aparece no currículo.

**Causa**: O nome do tópico está diferente entre os arquivos YAML relacionados.

**Exemplo do problema**:
- Seu arquivo `common.yml` tem um campo chamado `skills`
- Seu arquivo `specialization.yml` tem um campo chamado `technical_skills`
- O sistema não consegue ligar os dois, então a seção fica vazia

**Solução**:
1. Abra seu arquivo `common.yml` e anote os nomes dos campos (ex: `skills`, `education`)
2. Abra seu arquivo `specialization.yml` e **use os mesmos nomes**
3. Verifique também o arquivo `topics/pt_br.yml` — os nomes devem ser idênticos
4. Clique em **Aplicar** → **Gerar PDFs**

**Dica**: Use o arquivo de exemplo (`example_common.yml`) como referência dos nomes corretos.

---

### ❌ A foto não aparece no currículo

**Sintoma**: Você adicionou uma foto, mas ela não aparece no PDF.

**Possíveis causas**:
- Caminho do arquivo incorreto
- Prefixo `assets/` ausente
- Campo de imagem vazio

**Solução**:
1. Certifique-se de que sua foto está em `infrastructure/file_storage/storage/assets/`
2. Abra o arquivo `infrastructure/file_storage/storage/configs/picture.yml`
3. Verifique que está assim:
```yaml
file: "assets/sua-foto.jpg"
```
4. Se não quiser foto, deixe assim:
```yaml
file: None
```
5. Clique em **Aplicar** → **Gerar PDFs**

**Nota**: O sistema ajusta automaticamente o layout quando não há imagem (você não perde espaço).

---

### ❌ Erro na indentação do YAML — "não reconhece campos"

**Sintoma**: O sistema não reconhece um campo que você criou ou diz que há erro.

**Causa**: YAML é sensível à **indentação**. Você provavelmente usou Tab em vez de espaços.

**Solução**:
1. Abra o arquivo problemático na interface
2. Revise a indentação — **use apenas espaços**, nunca tabulação
3. Compare com o arquivo de exemplo — copie a indentação dele
4. Clique em **Aplicar**

**Dica**: A maioria dos editores mostra a indentação com linhas verticais. Se vê "TAB" escrito, troque por 2-4 espaços.

---

### ❌ PDF gerado está em branco ou com erro

**Sintoma**: O PDF foi criado, mas está vazio ou mostra mensagem de erro.

**Causa**: Geralmente é um problema na estrutura dos dados YAML.

**Solução**:
1. Verifique se todos os arquivos (common + specialization + topics) têm **campos com os mesmos nomes**
2. Verifique a **indentação**
3. Verifique se não há campos vazios onde deveria haver conteúdo
4. Use o arquivo `example_common.yml` como referência

Se o problema persistir:
- Abra o terminal e veja se há mensagens de erro
- Copie a estrutura completa do arquivo de exemplo
- Troque apenas os valores, não os nomes dos campos

---

### ❌ Alguns textos da interface aparecem em inglês

**Sintoma**: Mesmo trocando o idioma, botões ou mensagens ficam em inglês.

**Causa**: Limitação conhecida do Streamlit.

**Solução**:
1. Clique em ⋮ (menu) → **Rerun**
2. Ou simplesmente **atualize a página do navegador** (F5)
3. A interface inteira será recarregada em português

---

## 📖 Entendendo YAML (sem assustar)

YAML é apenas um **formato simples de texto** para organizar dados. Você provavelmente já usou algo parecido sem saber.

### O que é YAML?

YAML é uma forma de escrever informações estruturadas usando texto simples. Parece assim:

```yaml
name: "João Silva"
email: "joao@example.com"
age: 30
```

**Cada linha** tem:
- Um **nome** (esquerda): `name`, `email`, `age`
- Uma **dois-pontos**: `:`
- Um **valor** (direita): `"João Silva"`, `"joao@example.com"`, `30`

### Regras importantes

1. **Espaços são importantes** — indentação define estrutura
   ```yaml
   person:
     name: "João"        ← 2 espaços de indentação
     email: "joao@ex.com"  ← mesma indentação
   ```

2. **Nunca use Tab** — sempre use espaços (2 ou 4)

3. **Listas usam hífen**:
   ```yaml
   skills:
     - Python
     - JavaScript
     - SQL
   ```

4. **Aninhamento mostra relação**:
   ```yaml
   education:           ← Categoria principal
     - title: "Graduação"     ← Dentro de education
       institution: "USP"     ← Dentro de title
   ```

### Exemplo completo

```yaml
name: "Maria Santos"
email: "maria@example.com"

education:
  - title: "Bacharelado em Engenharia"
    institution: "USP"
    date: "2015 - 2019"

skills:
  - label: "Linguagens"
    items:
      - "Python"
      - "JavaScript"
  - label: "Frameworks"
    items:
      - "Django"
      - "React"
```

**Lê-se assim:**
- Pessoa: Maria Santos, email: maria@example.com
- Educação: Bacharelado em Engenharia na USP (2015-2019)
- Habilidades: Linguagens (Python, JavaScript) e Frameworks (Django, React)

---

## 💡 Dica de ouro: Copie a estrutura do exemplo

**Você não precisa entender YAML perfeitamente.**

A melhor estratégia é:
1. Abra o arquivo de exemplo (`example_common.yml`)
2. **Copie a estrutura inteira** (nomes dos campos, indentação)
3. **Altere apenas os valores** (nomes, datas, etc.)
4. Mantenha a indentação idêntica

Dessa forma, você evita erros de sintaxe YAML.

---

## 🎨 Personalização avançada (opcional)

Se você quer customizar cores, fonts ou estrutura do PDF:

### Mudar cores e fontes

Abra `infrastructure/file_storage/storage/configs/styles.yml` — contém definições visuais (cores, tamanhos, fontes).

Exemplos:
```yaml
BodyStyle:
  fontSize: 11
  textColor: black
  alignment: left
```

### Mudar layout das seções

Abra `infrastructure/file_storage/storage/templates/default.yml` — define como cada seção é mostrada.

Exemplos de padrões:
```yaml
skills:
  pattern: "<b>{{label}}:</b> {{items|join(', ')}}<br/>"
  style: "BodyStyle"
```

**Filtros disponíveis**:
- `|join(', ')` — separa itens com vírgulas
- `|prefix('• ')` — adiciona • antes de cada item
- `|map('Certificado: {}')` — transforma cada item

Não mexa nisso a menos que tenha certeza do que está fazendo!

---

## ▶️ Executando o projeto manualmente

```bash
pip install -r requirements.txt
pip install -r requirements-ui.txt

python infrastructure/start.py
```

A interface será aberta no navegador.

---

## 📄 Estrutura atual do projeto

> A estrutura abaixo reflete o estado atual do projeto e pode evoluir com o tempo.

```text
|-- infrastructure
|-- presentation
|-- scripts
|-- requirements.txt
|-- requirements-ui.txt
|-- README.md
|-- README-pt-BR.md
```

---

## ✅ Recomendação final

Sempre que possível, utilize a **interface gráfica** para criar e editar currículos.

Ela foi pensada para guiar o processo, reduzir erros e tornar o uso acessível mesmo para quem não é da área de desenvolvimento.

Em caso de dúvidas, utilize os arquivos de exemplo como referência inicial.