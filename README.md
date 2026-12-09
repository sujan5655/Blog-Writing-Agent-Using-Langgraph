# BlogCraft AI --- AI Blog Writer

BlogCraft AI is an AI-powered blog writing application built with
**Streamlit**, **LangGraph**, and **OpenAI**. It turns a topic into a
structured blog post through a multi-step writing workflow. When needed,
the workflow can research the topic with Tavily and generate supporting
images.

## Features

- **Topic-based blog generation** --- enter a topic and generate a
  complete blog post.
- **Research when needed** --- the workflow can use Tavily Search to
  gather supporting information.
- **Structured planning** --- an orchestrator creates a writing plan
  before the content is drafted.
- **Parallel writing** --- worker nodes generate individual sections
  of the blog.
- **Content reduction and refinement** --- generated sections are
  combined into a final article.
- **AI image generation** --- the workflow can create and place
  relevant images in the article.
- **Streamlit dashboard** --- generate, preview, and download the
  finished blog in Markdown format.

## How It Works

The application uses a LangGraph workflow to coordinate the writing
process:

1.  **Router** determines whether the topic requires external research.
2.  **Research** gathers relevant information using Tavily when
    required.
3.  **Orchestrator** creates a structured plan for the blog.
4.  **Workers** write the planned sections, with independent sections
    generated in parallel.
5.  **Reducer** combines and refines the sections into one article.
6.  **Image planning and generation** identifies suitable image
    placements, generates images, and inserts them into the Markdown
    output.
7.  **Streamlit UI** displays the final article and generated images.

## Tech Stack

- **Python**
- **Streamlit** --- application interface
- **LangGraph** --- workflow orchestration
- **LangChain / ChatOpenAI** --- LLM integration
- **OpenAI API** --- blog writing and image generation
- **Tavily Search** --- optional web research
- **python-dotenv** --- environment variable management

## Project Structure

A typical project layout:

```text
blog_writing_ai_agent/
├── app.py                 # Streamlit application
├── agent.py               # LangGraph workflow and run() function
├── .env                   # Local API keys (do not commit)
├── .gitignore
├── requirements.txt       # Python dependencies
├── images/                # Generated images
└── README.md
```

Your actual folder layout may include additional notebooks, helper
modules, or generated files.

## Requirements

- Python 3.10 or later
- An OpenAI API key
- A Tavily API key if you want to use the research feature

## Getting Started

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd blog_writing_ai_agent
```

### 2. Create and activate a virtual environment

**Windows (PowerShell):**

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

If the project includes a `requirements.txt` file:

```bash
pip install -r requirements.txt
```

If it does not, install the packages used by the application and
workflow, then save the resolved dependencies:

```bash
pip install streamlit python-dotenv langgraph langchain-openai langchain-community tavily-python
pip freeze > requirements.txt
```

> Image generation uses the OpenAI API from the workflow. Make sure your
> installed OpenAI/LangChain packages are compatible with the code in
> `agent.py`.

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=your_openai_api_key
TAVILY_API_KEY=your_tavily_api_key
```

- `OPENAI_API_KEY` is required for the language model and image
  generation.
- `TAVILY_API_KEY` is required when the research workflow uses Tavily.

Keep your real API keys private. Do not commit `.env` to GitHub.

### 5. Run the application

From the project root, run:

```bash
streamlit run app.py
```

Streamlit will print a local URL in the terminal. Open that URL in your
browser to use the application.

## Using the App

1.  Open the application in your browser.
2.  Enter a topic in the blog topic field.
3.  Select **Generate Blog**.
4.  Wait for the LangGraph workflow to finish.
5.  Read the generated article in the preview tab.
6.  View generated images in the images tab, when available.
7.  Download the article as a Markdown (`.md`) file.

## Generated Files

Generated images are saved locally in the project's `images/` directory.
The final blog is displayed in the application and can be downloaded as
a Markdown file.

If you deploy the application, make sure the deployment environment has
permission to write to the image output directory and that generated
files are stored somewhere persistent if they need to survive restarts.

## Security Notes

- Never hard-code API keys in Python source files.
- Keep `.env` out of version control.
- If an API key is exposed, revoke it and create a replacement.
- Avoid publishing generated files that contain private or sensitive
  information.

## Troubleshooting

**The app reports that `OPENAI_API_KEY` is missing**

- Confirm that `.env` is in the project root.
- Check that the variable is named exactly `OPENAI_API_KEY`.
- Restart Streamlit after changing environment variables.

**The app reports `NameError: run is not defined`**

- Confirm that `app.py` imports the workflow function:

  ```python
  from agent import run
  ```

- Make sure `agent.py` is in the same directory as `app.py` and
  defines `run()`.

**Tavily research fails**

- Confirm that `TAVILY_API_KEY` is set correctly.
- Check that your Tavily account/API access is active.
- If research is optional in your workflow, test a topic that does not
  require research.

**Generated images do not appear**

- Check that the workflow successfully generated the images.
- Confirm that the image files exist in the `images/` directory.
- Verify that the filenames returned by the workflow match the
  filenames used by the Streamlit UI.

## Future Improvements

- Add user authentication and saved blog history.
- Allow users to select writing tone, audience, and article length.
- Add export options such as PDF and DOCX.
- Store generated images and articles in persistent cloud storage.
- Add workflow progress reporting and retry handling.
