# 📄 Curriculo — PDF Resume Generator

![alt text](doc_assets/helcome.png)

A simple PDF resume generator focused on **ease of use**, **customization**, and **reusability**. All content is configured via YAML files and can be edited through a web interface, requiring no advanced technical knowledge.

The goal of this project is to enable anyone to create professional resumes in different languages, with varied structures, reusing data and keeping everything organized — **without editing code**.

This project is designed for non-technical users. While it uses YAML files (a simple configuration format) internally, the web-based interface guides the entire process and reduces the chance of errors.

---

## 🎯 Project Goals

- Create professional PDF resumes easily, **without technical knowledge**
- Clearly separate **data** (content), **layout** (structure/design), and **translations**
- Support **multiple languages** and **specializations** (e.g., Java, Python, Frontend, etc.)
- Generate **ATS-safe resumes** (compatible with Applicant Tracking Systems)
- Provide a **web-based interface** — no need to edit files directly
- **Reuse data** to create different resume versions

---

## ⚡ Quick Start — Create Your First Resume in 5 Minutes

This guide is for anyone who wants to see the resume working quickly, **without understanding technical details**.

You'll use the web interface, which comes pre-configured with example files and is ready to use.

### 1️⃣ Open the Application

In the `scripts` folder, run the appropriate file for your system:

- **Windows**: Double-click `start.ps1` (or open PowerShell in that folder and run: `.\start.ps1`)
- **Linux / macOS**: In terminal: `bash scripts/start.sh`

The script will:
- ✅ Set up the environment automatically
- ✅ Install necessary dependencies
- ✅ Open the web interface in your browser (http://localhost:8501)

⏳ **First time only**: The first execution may take ~30-60 seconds. This is normal (Streamlit is initializing).

### 2️⃣ Use the Example File (Don't Create Anything Yet)

The project comes with sample data ready to explore:

- Information about a fictional person (John Doe)
- One specialization: Python
- A sample PDF resume already generated

**You DON'T need to create or edit anything in this first step.**

### 3️⃣ View the Example Resume

In the interface:

1. Look at the **left panel** (editor)
2. Look at the **right panel** (PDF preview)
3. If no files appear, click on a folder in the left panel (e.g., `content`)
4. Select the file `example_common.yml` or similar

The preview will appear **immediately** on the right panel.

### 4️⃣ Download the Example PDF

With the resume selected on the right panel:
- Click the **📥 Download** button
- The file `example_john_doe_example_python.pdf` will be downloaded

### 5️⃣ Done! 🎉 The System is Working.

If you managed to:
- ✅ Open the interface
- ✅ View the resume
- ✅ Download the PDF

**Then you're ready to create your own resume.**

---

## ℹ️ Next Steps

Now that you've confirmed everything works, you can:

1. **[Create your personal data](#-creating-your-first-resume-practical-guide)** — replace the example information with yours
2. **[Add a photo](#-photo-in-resume)** — upload your profile picture
3. **[Explore languages](#-languages-and-known-limitations)** — create versions in Portuguese, Spanish, etc.
4. **[Create specializations](#-creating-your-first-resume-practical-guide)** — Java, Frontend, Data Science, etc.

⚠️ **Note**: Resume data is stored in YAML files (a simple text format). The web interface just opens an editor for these files. Incorrect changes may affect the result, but **following the existing examples is sufficient** in most cases.

---

## 🧩 How the System Works (Key Concepts)

The concepts below explain how the system organizes data internally. **You don't need to memorize them** — just understand the general idea to know where to put your information.

### 📋 Templates (Resume Structure)

A **template** is like a "template" that defines:
- **Which sections** appear in the resume (Experience, Education, Skills, etc.)
- **How each section is formatted** (order, colors, styles)

Example: A template might say "show skills in bold, separated by commas"

**For non-technical users**: You **don't need to edit** templates. The project comes with a ready-made template (`default.yml`).

---

### 🗂️ Topics (Section Titles)

**Topics** are the **names of sections** in each language.

Example:
- In **English**: "Professional Experience", "Technical Skills", "Education"
- In **Portuguese**: "Experiência Profissional", "Habilidades Técnicas", "Educação"

Each language has its own topics file.

**For non-technical users**: When creating a new language, you create a topics file with the section names in that language.

---

### 💾 Resume Data (Your Personal Information)

Your data is separated into **two types of files**:

#### 📄 Common (`{language}_common.yml`)
Contains **shared** information across all your specializations:
- Full name
- Email, phone
- Professional summary (optional)
- Education
- Languages you speak
- Professional experience (general structure)

**Example**: `en_common.yml` (your data in English)

#### 🎯 Specialization (`{language}_{specialization}.yml`)
Contains **specific** information for a professional area:
- Resume title (e.g., "Python Developer", "Java Backend Engineer")
- Technical skills for that specialization
- Technical details of experience
- Relevant courses and certifications

**Examples**: 
- `en_java.yml` — resume focused on Java
- `en_python.yml` — resume focused on Python

**Why separate?** Imagine you're a Java and Python developer. Instead of duplicating your personal information, you create:
- 1 `common` file with your basic data
- 1 `java` file with Java skills
- 1 `python` file with Python skills

Result: **3 different resumes** with shared personal data.

---

### 📊 How the System Builds the Final Resume

1. **Loads** the `common` file (your base data)
2. **Loads** the specialization file (e.g., Java)
3. **Merges** the two (specialization overwrites common when there's a conflict)
4. **Applies** the template (formats visually)
5. **Generates** the final PDF

**For non-technical users**: You just need to fill in the data. The system handles the rest automatically.

---

## 🖥 Web Interface — How to Use

The web interface is the **simplest and recommended** way to use the system.

It works in your browser and allows you to create, edit, and organize your resumes without manually editing files.

### 🎛️ Available Actions in the Interface

| Action | What it does | When to use |
|--------|-----------|------------|
| <img src="presentation/assets/interface_language_en.png" width="12" /> **Change language** | Switches the interface between Portuguese and English | Whenever you want to work in another language |
| 📂 **Create Topics** | Creates a new structure file for a language | Before creating a new language (e.g., Spanish) |
| 📚 **Create Specialization** | Creates a new specialization file (e.g., Java, Python) | When you want a resume focused on a different area |
| 🖼️ **Add Photo** | Uploads a profile picture | To include your photo in the resume |
| ▶️ **Generate PDFs** | Regenerates all resumes | If you made changes and want to see the result |
| 🗑️ **Delete** | Removes the currently open file | To clean up unused specializations |

⚠️ **Important**: Editing **does not auto-save**. Always click **Apply** or **Save** after making changes.

---

### 👁️ Preview and Download

- The **right panel** displays a live preview of your resume
- You can **select which resume to view** using the left panel
- Click **📥 Download** to save the PDF to your computer

---

## 📂 File Structure

All editable files are located in:

```
infrastructure/file_storage/storage
```

Even when using the web interface, data is edited directly in YAML files.
The interface makes editing easier, but still requires attention to indentation and field names.

⚠️ **Important**: YAML files are sensitive to indentation. Always use spaces, never tabs.

---

## 📸 Photo in Resume

- Using a photo in your resume is optional.

In `config\picture.yml`:
```yaml
file: None
```

- The default system folder is `\infrastructure\file_storage\storage\assets\`. To use it in `picture.yml`, use the `assets` prefix:

```yaml
file: "assets/profile.jpeg"
```

- If you want to use another file, you can specify its location
- When using the webcam, your browser will request camera permission

---

## 🌐 Languages and Known Limitations

- The interface supports multiple languages
- Some actions remain in English (e.g., taking a photo, applying changes)
- When changing the language, some popups may keep the title in the previous language
  - This is fixed by restarting the application

---

## 🎓 Creating Your First Resume (Practical Guide)

Now that you understand the Quick Start and concepts, let's create your own resume from scratch.

### Simple Roadmap (3 Steps)

#### Step 1: Edit Personal Information (Common)

In the interface:

1. Open the file `en_common.yml` (or `pt_br_common.yml` for Portuguese)
2. Modify:
   - `name`: your full name
   - `email`: your email
   - `phone`: your phone
   - Education, languages, experience sections (follow the example structure)
3. Click **Apply**

**Tip**: Use the example as a guide — follow the same structure and indentation.

#### Step 2: Create Your Specialization

In the interface:

1. Click **📚 Create Specialization**
2. Choose the language (pt_br or en)
3. Give it a name (e.g., "python", "java", "frontend")
4. A new file will be created automatically

Now edit that new file with specific information:
- Professional title
- Technical skills
- Experience details (related to that specialization)
- Relevant courses and certifications

#### Step 3: Generate and Download

1. Click **▶️ Generate PDFs**
2. Your resume will be created automatically
3. Select it in the left panel
4. Click **📥 Download**

**Done!** You have your first resume.

---

## 📝 Data Structure (For Better Understanding)

If you want to know exactly how to fill in your data, observe this structure:

### Example Common File

```yaml
name: "Your Full Name"
email: "your.email@example.com"
phone: "+1 (555) 123-4567"

education:
  - title: "Bachelor of Science in Computer Science"
    institution: "University Name"
    date: "2015 - 2019"

languages:
  - name: "English"
    level: "Native"
  - name: "Spanish"
    level: "Fluent"

experiences:
  - id: "exp1"
    title: "Senior Developer"
    company: "Company A"
    duration: "2021 - Present"
```

### Example Specialization File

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

**Notes**:
- The `id` field in experiences links base experiences (in common) with specific details (in specialization)
- Maintain indentation with **spaces** (never use Tab)
- Text in quotes should use `"quotes"`

---

### Templates

Currently the project supports only the `default` template.

The template defines how YAML file data will be displayed in the PDF.

Simplified example of `default.yml`:

```yaml
summary:
  pattern: "{{description}}"
  style: BodyStyle

skills:
  pattern: "<b>{{label}}:</b> {{items|join(', ')}}<br/>"
  style: BodyStyle
```

Each section:

- Defines a `pattern`
- Can use filters
- Can apply styles

- Important: The names between `{{name}}` must match those used in YAML, otherwise the system won't perform the substitution correctly.

---

### Available Filters in Templates

- `join(separator)`
- `prefix(separator)`
- `suffix(separator)`
- `map('template {}')`

#### Usage Examples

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

### Generating and Locating PDFs

Generated PDF files are located in:

```
infrastructure/file_storage/storage/processed
```

Each combination of language + specialization generates a different PDF.

---

### Note on Folder Mapping in the Interface

There's a known limitation:

- Files only appear after clicking on a folder

The expected behavior would be to open automatically, but for now we recommend always clicking on the desired folder.

---

## 🛠️ Common Problems and How to Solve Them

This section brings together situations users face while using the system and practical solutions.

### ❌ The Web Interface Takes a Long Time to Open on First Run

**Symptom**: You ran the script, but nothing happens for 1-2 minutes.

**Cause**: Streamlit (the platform running the interface) is loading and compiling everything.

**Solution**:
1. Wait patiently
2. You'll see a message "Running on http://localhost:8501"
3. Open that URL in your browser
4. **Next times will be faster**

---

### ❌ The Browser Doesn't Open Automatically

**Symptom**: The terminal shows "Running on..." but the browser doesn't open.

**Solution**:
1. Copy the URL from the terminal (probably `http://localhost:8501`)
2. Paste it in your browser's address bar
3. Press Enter

---

### ❌ No Files Appear in the Web Interface

**Symptom**: You opened the interface, but the file list is empty.

**Cause**: Known limitation — files only appear after interacting with folders.

**Solution**:
1. In the left panel (editor), look for folders
2. Click on **content** or another folder
3. Files will appear instantly
4. If still nothing appears, click **Generate PDFs** to force an update

---

### ❌ Changes I Made Were Not Saved

**Symptom**: I edited a file, but the changes don't appear in the PDF.

**Cause**: The interface **does not auto-save**. You need to click a save button.

**Solution**:
1. Make your edits in the left panel
2. **Click "Apply" or "Save"** (button visible in the editor)
3. Wait a few seconds
4. Click **Generate PDFs** to see the result

---

### ❌ A Topic Doesn't Appear in the Generated PDF

**Symptom**: An expected section (e.g., "Skills", "Education") doesn't appear in the resume.

**Cause**: The topic name is different between related YAML files.

**Example of the problem**:
- Your `common.yml` file has a field called `skills`
- Your `specialization.yml` file has a field called `technical_skills`
- The system can't link them, so the section appears empty

**Solution**:
1. Open your `common.yml` file and note the field names (e.g., `skills`, `education`)
2. Open your `specialization.yml` file and **use the same names**
3. Also check your `topics/en.yml` file — the names must be identical
4. Click **Apply** → **Generate PDFs**

**Tip**: Use the example file (`example_common.yml`) as a reference for correct names.

---

### ❌ The Photo Doesn't Appear in the Resume

**Symptom**: You added a photo, but it doesn't appear in the PDF.

**Possible causes**:
- Incorrect file path
- Missing `assets/` prefix
- Image field is empty

**Solution**:
1. Make sure your photo is in `infrastructure/file_storage/storage/assets/`
2. Open the file `infrastructure/file_storage/storage/configs/picture.yml`
3. Verify it looks like this:
```yaml
file: "assets/your-photo.jpg"
```
4. If you don't want a photo, leave it like this:
```yaml
file: None
```
5. Click **Apply** → **Generate PDFs**

**Note**: The system automatically adjusts the layout when there's no image (you don't lose space).

---

### ❌ YAML Indentation Error — "Doesn't Recognize Fields"

**Symptom**: The system doesn't recognize a field you created or says there's an error.

**Cause**: YAML is sensitive to **indentation**. You probably used Tab instead of spaces.

**Solution**:
1. Open the problematic file in the interface
2. Review the indentation — **use only spaces**, never tabs
3. Compare with the example file — copy its indentation
4. Click **Apply**

**Tip**: Most editors show indentation with vertical lines. If you see "TAB" written, replace it with 2-4 spaces.

---

### ❌ Generated PDF is Blank or Has an Error

**Symptom**: The PDF was created, but it's empty or shows an error message.

**Cause**: Usually a problem in YAML data structure.

**Solution**:
1. Verify that all files (common + specialization + topics) have **fields with the same names**
2. Check the **indentation**
3. Check that there are no empty fields where there should be content
4. Use the `example_common.yml` file as a reference

If the problem persists:
- Open the terminal and check for error messages
- Copy the complete structure from the example file
- Only change the values, not the field names

---

### ❌ Some Interface Texts Appear in Portuguese

**Symptom**: Even after changing the language, buttons or messages stay in Portuguese.

**Cause**: Known Streamlit limitation.

**Solution**:
1. Click ⋮ (menu) → **Rerun**
2. Or simply **refresh the browser page** (F5)
3. The entire interface will reload in English

---

## 📖 Understanding YAML (Without Fear)

YAML is just a **simple text format** for organizing data. You've probably used something similar without realizing it.

### What is YAML?

YAML is a way to write structured information using plain text. It looks like this:

```yaml
name: "John Smith"
email: "john@example.com"
age: 30
```

**Each line** has:
- A **name** (left): `name`, `email`, `age`
- A **colon**: `:`
- A **value** (right): `"John Smith"`, `"john@example.com"`, `30`

### Important Rules

1. **Spaces are important** — indentation defines structure
   ```yaml
   person:
     name: "John"        ← 2 spaces of indentation
     email: "john@ex.com"  ← same indentation
   ```

2. **Never use Tab** — always use spaces (2 or 4)

3. **Lists use hyphens**:
   ```yaml
   skills:
     - Python
     - JavaScript
     - SQL
   ```

4. **Nesting shows relationships**:
   ```yaml
   education:           ← Main category
     - title: "Degree"        ← Inside education
       institution: "MIT"     ← Inside title
   ```

### Complete Example

```yaml
name: "Maria Santos"
email: "maria@example.com"

education:
  - title: "Bachelor of Science in Engineering"
    institution: "MIT"
    date: "2015 - 2019"

skills:
  - label: "Languages"
    items:
      - "Python"
      - "JavaScript"
  - label: "Frameworks"
    items:
      - "Django"
      - "React"
```

**Reads as:**
- Person: Maria Santos, email: maria@example.com
- Education: BS in Engineering from MIT (2015-2019)
- Skills: Languages (Python, JavaScript) and Frameworks (Django, React)

---

## 💡 Golden Tip: Copy the Example Structure

**You don't need to understand YAML perfectly.**

The best strategy is:
1. Open the example file (`example_common.yml`)
2. **Copy the entire structure** (field names, indentation)
3. **Change only the values** (names, dates, etc.)
4. Keep the indentation identical

This way, you avoid YAML syntax errors.

---

## 🎨 Advanced Customization (Optional)

If you want to customize colors, fonts, or PDF structure:

### Change Colors and Fonts

Open `infrastructure/file_storage/storage/configs/styles.yml` — contains visual definitions (colors, sizes, fonts).

Examples:
```yaml
BodyStyle:
  fontSize: 11
  textColor: black
  alignment: left
```

### Change Section Layout

Open `infrastructure/file_storage/storage/templates/default.yml` — defines how each section is displayed.

Examples of patterns:
```yaml
skills:
  pattern: "<b>{{label}}:</b> {{items|join(', ')}}<br/>"
  style: "BodyStyle"
```

**Available filters**:
- `|join(', ')` — separates items with commas
- `|prefix('• ')` — adds • before each item
- `|map('Certified: {}')` — transforms each item

Don't edit this unless you know what you're doing!

---

## ▶️ Running the Project Manually

```bash
pip install -r requirements.txt
pip install -r requirements-ui.txt

python infrastructure/start.py
```

The web interface will open in your browser.

---

## 📄 Current Project Structure

> The structure below reflects the current state of the project and may evolve over time.

```text
|-- infrastructure
|-- presentation
|-- scripts
|-- requirements.txt
|-- requirements-ui.txt
|-- README.md
|-- README-en.md
```

---

## ✅ Final Recommendation

Whenever possible, use the **web interface** to create and edit resumes.

It was designed to guide the process, reduce errors, and make usage accessible even for those who are not in software development.

If you have questions, use the example files as your initial reference.
