# 4-mini-project
# 🚀 Social Media Engagement Studio

An AI-powered web application built using **Python, Streamlit, and Groq AI** to analyze social media engagement and generate creative content ideas.

## 🌐 Live Application

**Try the application here:**

👉 https://social-media-attiration.streamlit.app/

## 📌 About the Project

Social Media Engagement Studio helps users understand social media performance through data analysis and AI-powered content recommendations.

It analyzes engagement patterns across different social media platforms and content types, helping users identify what works best and generate new content ideas.

## ✨ Features

- 📊 **Engagement Analysis** – Analyze social media engagement rates.
- 📱 **Platform Comparison** – Compare engagement across different platforms.
- 📝 **Content Analysis** – Understand the performance of different content types.
- 🏆 **Top Performing Posts** – Identify posts with the highest engagement.
- 🤖 **AI Content Generation** – Generate 5 creative social media content ideas using Groq AI.
- 📥 **Download Results** – Download generated content ideas in JSON format.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | Web application interface |
| Pandas | Data processing and analysis |
| Plotly | Data visualization |
| Groq API | AI-powered content generation |
| python-dotenv | Environment variable management |

## 📂 Project Structure

```text
4-mini-project/
│
├── app.py
├── requirements.txt
├── social_media_engagement_dataset.csv
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/lathishvarma07-dev/my-ai-portfolio.git
```

### 2. Navigate to the project directory

```bash
cd my-ai-portfolio/my-ai-portfolio-template/4-mini-project
```

### 3. Install the required packages

```bash
pip install -r requirements.txt
```

### 4. Configure the Groq API Key

Create a `.env` file in the project directory:

```env
GROQ_API_KEY=your_groq_api_key
```

Replace `your_groq_api_key` with your actual Groq API key.

**Important:** Never upload your `.env` file or API key to GitHub.

### 5. Run the application

```bash
streamlit run app.py
```

## 🚀 Deployment

The project is deployed using **Streamlit Community Cloud**.

🔗 Live Demo: https://social-media-attiration.streamlit.app/

## 📊 Dataset

The application uses a social media engagement dataset containing information such as:

- Social media platform
- Content type
- Engagement rate
- Content length
- Hashtag count
- Day of the week
- Posting hour

The dataset is used to analyze engagement trends and generate useful insights.

## 🎯 Project Objective

The main objective is to combine data analytics and artificial intelligence to help users understand social media engagement and create better content strategies.

## 👨‍💻 Author

**Lathish Varma**

GitHub: https://github.com/lathishvarma07-dev

---

⭐ If you find this project useful, feel free to explore the live application!

**Built with ❤️ using Python, Streamlit, and Groq AI.**
