# 🐣 TweetiePie

**AI-Powered Multi-Agent Tweet Generation System using LangGraph, Google Gemini, and Streamlit**

**TweetiePie** is an **AI-driven tweet generation assistant** designed to craft witty, creative, and engaging tweets from any topic you provide.
Built using **LangGraph**, **Google Gemini**, and **Streamlit**, the system leverages a **multi-agent architecture** where one agent generates the tweet while another — the *critic agent* — evaluates, refines, and validates it for clarity, creativity, and tone.

Whether you’re a **content creator**, **marketer**, or just exploring the power of AI creativity, **TweetiePie** helps you ideate and polish tweets that truly stand out.

---

## 🚀 Overview

**TweetiePie** blends **AI creativity** with **structured reasoning** through LangGraph’s multi-agent orchestration.
Here’s how it works under the hood:

1. **Creator Agent** — Generates the first draft tweet from your topic.
2. **Critic Agent** — Reviews, scores, and refines the draft for tone, engagement, and style.
3. **Final Output** — A concise, platform-ready, and creative tweet optimized for social sharing.

The user simply enters a topic or prompt, and TweetiePie takes care of the rest — generating and refining a compelling tweet in real-time through a **Streamlit-based interactive interface**.

---

## ✨ Key Features

* **🧠 Multi-Agent Architecture**
  Combines a **creator agent** for content generation and a **critic agent** for refinement and validation, ensuring high-quality tweet output.

* **💬 Prompt-Based Tweet Creation**
  Enter any topic — TweetiePie transforms it into a polished, on-brand tweet using Gemini’s advanced language generation.

* **🎨 Creative Refinement Loop**
  The critic agent improves clarity, phrasing, and emotional tone while ensuring platform-length compliance.

* **⚡ Real-Time Interactivity**
  Built with **Streamlit**, enabling seamless streaming responses and live feedback as the tweet is generated and reviewed.

* **🌍 Gemini-Powered Creativity**
  Harnesses **Google Gemini**’s contextual intelligence and linguistic creativity for expressive, impactful tweets.

* **🧩 Modular & Extensible Design**
  Easily extendable to include agents for **hashtag optimization**, **trend analysis**, or **engagement prediction**.

---

## 🧰 Tech Stack

| Category               | Technology            |
| ---------------------- | --------------------- |
| Framework              | **LangGraph**         |
| Language Model         | **Google Gemini**     |
| Frontend / UI          | **Streamlit**         |
| Backend                | **Python 3.10+**      |
| Deployment             | **Docker**            |
| Environment Management | **dotenv**            |

---

## ⚙️ Setup & Installation

1. **Clone the Repository**

   ```bash
   git clone https://github.com/yourusername/TweetiePie.git
   cd TweetiePie
   ```

2. **Create a `.env` File**
   Add your Gemini API key:

   ```bash
   GEMINI_API_KEY=your_google_gemini_key
   ```

3. **Install Dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Run the Application**

   ```bash
   docker build -t tweetiepie .
   docker run -p 8501:8501 tweetiepie
   ```

5. **Access the App**
   Visit 👉 `http://localhost:8501` in your browser.

---

## 💡 Example Workflow

1. Enter a topic, e.g.

   > “AI in everyday life”

2. **Creator Agent** drafts:

   > “AI is no longer science fiction — it’s making coffee, driving cars, and writing tweets (like this one). ☕🤖 #AI #TechLife”

3. **Critic Agent** evaluates and refines:

   * Adjusts humor and engagement tone
   * Checks length and readability
   * Suggests better phrasing or hashtags

4. **Final Tweet Output:**

   > “AI isn’t the future — it’s your co-pilot today. From cars to coffee, it’s already rewriting daily life. ☕🤖 #AI #Innovation”

---

## 🎯 Use Cases

* 🐦 **Tweet Generation** – Instantly produce creative tweets on any topic.
* 💬 **Content Refinement** – Improve engagement, style, and tone automatically.
* 🧠 **Brainstorming Tool** – Use AI to overcome writer’s block and spark ideas.
* 📈 **Social Media Strategy** – Prototype and test tweet variants before posting.

---

## 🧭 Future Enhancements

* 🔍 Hashtag and trend optimization
* 🧾 Multi-tweet thread generation
* 📅 Post scheduling and export
* 📊 Engagement predictor agent
* 🌐 Integration with X (Twitter) API for auto-posting

---

## 🤝 Contributing

Contributions are welcome!
If you’d like to improve TweetiePie, submit an issue, suggest a feature, or create a pull request.

---

## 🌟 Acknowledgements

Special thanks to:

* **LangGraph** – for enabling multi-agent orchestration
* **Google Gemini** – for creative and context-aware text generation
* **Streamlit** – for a sleek, real-time interactive UI

---
