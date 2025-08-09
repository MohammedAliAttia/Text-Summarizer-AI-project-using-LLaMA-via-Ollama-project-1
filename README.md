# 🦙 LLaMA Text Summarizer

A powerful AI-powered text summarization application that uses the LLaMA model via Ollama for intelligent text summarization. Built with FastAPI for the backend and Streamlit for an intuitive frontend interface.

## 🌟 Features

- **Local AI Processing**: Uses LLaMA model running locally via Ollama
- **Fast API Backend**: RESTful API built with FastAPI
- **Interactive Frontend**: User-friendly Streamlit interface
- **Customizable Summaries**: Adjustable summary length and model selection
- **Real-time Health Monitoring**: Backend and Ollama connection status
- **Download Summaries**: Export generated summaries as text files
- **Responsive Design**: Works on desktop and mobile devices

## 🏗️ Architecture

\`\`\`
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Streamlit     │───▶│    FastAPI      │───▶│     Ollama      │
│   Frontend      │    │    Backend      │    │   (LLaMA)       │
│  (Port 8501)    │    │  (Port 8000)    │    │ (Port 11434)    │
└─────────────────┘    └─────────────────┘    └─────────────────┘
\`\`\`

## 📋 Prerequisites

- Python 3.8 or higher
- Ollama installed and running
- At least 8GB RAM (recommended for LLaMA models)

## 🚀 Quick Start

### 1. Clone the Repository

\`\`\`bash
git clone https://github.com/yourusername/llama-text-summarizer.git
cd llama-text-summarizer
\`\`\`

### 2. Set Up Python Environment

\`\`\`bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\\Scripts\\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
\`\`\`

### 3. Install and Set Up Ollama

1. **Download Ollama**: Visit [https://ollama.com](https://ollama.com) and download for your OS
2. **Install Ollama**: Follow the installation instructions
3. **Pull LLaMA model**:
   \`\`\`bash
   ollama pull llama2
   \`\`\`
4. **Verify installation**:
   \`\`\`bash
   ollama list
   \`\`\`

### 4. Run the Application

#### Start the Backend (Terminal 1):
\`\`\`bash
cd backend
uvicorn main:app --reload
\`\`\`

#### Start the Frontend (Terminal 2):
\`\`\`bash
cd frontend
streamlit run app.py
\`\`\`

### 5. Access the Application

- **Frontend**: Open [http://localhost:8501](http://localhost:8501)
- **Backend API**: [http://localhost:8000](http://localhost:8000)
- **API Documentation**: [http://localhost:8000/docs](http://localhost:8000/docs)

## 📁 Project Structure

\`\`\`
llama-text-summarizer/
│
├── backend/
│   └── main.py              # FastAPI backend server
│
├── frontend/
│   └── app.py               # Streamlit frontend application
│
├── venv/                    # Virtual environment (created after setup)
├── requirements.txt         # Python dependencies
├── README.md               # Project documentation
└── .gitignore              # Git ignore file
\`\`\`

## 🔧 Configuration

### Environment Variables (Optional)

Create a \`.env\` file in the root directory:

\`\`\`env
OLLAMA_URL=http://localhost:11434
DEFAULT_MODEL=llama2
BACKEND_PORT=8000
FRONTEND_PORT=8501
\`\`\`

### Available Models

The application supports any model available in Ollama:
- \`llama2\` (default)
- \`llama2:13b\`
- \`codellama\`
- \`mistral\`
- And more...

To add a new model:
\`\`\`bash
ollama pull model-name
\`\`\`

## 🛠️ API Endpoints

### Backend API Endpoints:

- \`GET /\` - Root endpoint
- \`GET /health\` - Health check for backend and Ollama
- \`POST /summarize/\` - Summarize text
- \`GET /models/\` - List available models

### Example API Usage:

\`\`\`bash
curl -X POST "http://localhost:8000/summarize/" \\
     -H "Content-Type: application/x-www-form-urlencoded" \\
     -d "text=Your long text here&model=llama2&max_length=150"
\`\`\`

## 🎯 Usage Tips

1. **Text Length**: Minimum 50 characters required for summarization
2. **Processing Time**: Larger texts may take 30-60 seconds to process
3. **Model Selection**: Different models may produce varying summary styles
4. **Summary Length**: Adjust the word count slider for desired summary length

## 🐛 Troubleshooting

### Common Issues:

1. **"Backend Disconnected"**
   - Ensure FastAPI server is running on port 8000
   - Check if the virtual environment is activated

2. **"Ollama Disconnected"**
   - Verify Ollama is installed and running
   - Check if the model is pulled: \`ollama list\`
   - Restart Ollama service

3. **"Request Timeout"**
   - Text might be too long
   - Try with shorter text or increase timeout in backend

4. **Model Not Found**
   - Pull the required model: \`ollama pull model-name\`
   - Check available models: \`ollama list\`

### Debug Mode:

Run FastAPI with debug logging:
\`\`\`bash
uvicorn backend.main:app --reload --log-level debug
\`\`\`

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch: \`git checkout -b feature-name\`
3. Commit changes: \`git commit -am 'Add feature'\`
4. Push to branch: \`git push origin feature-name\`
5. Submit a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [Ollama](https://ollama.com) for local LLM hosting
- [FastAPI](https://fastapi.tiangolo.com/) for the backend framework
- [Streamlit](https://streamlit.io/) for the frontend framework
- [Meta AI](https://ai.meta.com/) for the LLaMA model

## 📞 Support

If you encounter any issues or have questions:
1. Check the troubleshooting section above
2. Open an issue on GitHub
3. Contact the maintainers

---

**Happy Summarizing! 🚀**
