# SearchBy

`searchby` is a CLI tool designed to query and retrieve detailed explanations about network ports and general technical questions directly from your terminal. Powered by the OpenRouter API, it delivers intelligent, context-aware answers in multiple languages.

## Features

* **Port Analysis:** Quickly analyze vulnerabilities, protocols, and details regarding specific ports.
* **Custom Context:** Append additional external questions to your queries.
* **Multi-Language Support:** Get answers natively in English (`en`) or Turkish (`tr`).
* **Verbose Mode:** Toggle between short, concise summaries and in-depth, long-form explanations.

---

## Configuration

The application relies on an OpenRouter API key. Create a `.env` file in the root directory of the project and add your configurations:

```env
OPENROUTER_API_KEY=sk-or-v1-xxxxxxxxxx
MODEL_NAME=openrouter/free
```

---

## Installation

### Automated Installation

If you want a quick setup, simply make the installation script executable and run it:

```bash
chmod +x install.sh
./install.sh
```

### Manual Setup

Alternatively, you can configure the environment and set up the global CLI wrapper manually:

1. **Navigate to the project directory:**
```bash
cd /your/dir/searchby
```

2. **Create and activate a Python virtual environment:**
```bash
python3 -m venv venv
source venv/bin/activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

4. **Create a global symlink/wrapper:** To make the `searchby` command available system-wide, create a binary script:

```bash
sudo nano /usr/local/bin/searchby
```

Add the following content (make sure to replace `/your/dir/searchby` with your actual project path):

```bash
#!/bin/bash
/your/dir/searchby/venv/bin/python3 /your/dir/searchby/searchby.py "$@"
```

Save the file and make it executable:

```bash
sudo chmod +x /usr/local/bin/searchby
```

---

## Usage

```text
Usage: searchby.py [-h] -p P [-a A] [-v] [-l {en,tr}]

options:
  -h, --help          show this help message and exit
  -p P                Which port you ask?
  -a A                Have you external question?
  -v                  Enable long answer
  -l, --lang {en,tr}  Which language want to use? (default: en)
```

### Examples

* **Basic port look-up:**
```bash
searchby -p 443
```


* **Ask a specific question in Turkish:**
```bash
searchby -p 22 -a "Bu porttaki yaygın zafiyetler nelerdir?" -l tr
```


* **Get an in-depth, long-form answer:**
```bash
searchby -p 8080 -v
```

---

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.