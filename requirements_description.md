# Intelligent Research Paper Summarizer

## Software Requirements

### Programming Language
- Python 3.9+

### Web Interface
- Streamlit  

### PDF/Text Processing
- PyMuPDF (`fitz`)  
- NLTK  
- Textstat  

### Machine Learning
- scikit-learn  
- joblib  

### Deep Learning / NLP
- PyTorch  
- HuggingFace Transformers (FLAN-T5 Base)  

### Data Processing
- NumPy  
- Wordfreq  

### Operating System
- Windows 10 or higher  

---

##  Hardware Requirements

- **Processor:** Intel i3 or higher  
- **RAM:** Minimum 8 GB  
- **Storage:** Minimum 5 GB free  
- **GPU:** Optional (for faster processing)

---

##  Summary of Capabilities

- Upload research papers (PDF) via Streamlit  
- Extract and clean text from PDFs  
- Segment text into logical sections or chunks  
- Analyze text complexity using readability features  
- Classify readability as:
  - School level  
  - Undergraduate level  
  - Expert level  
- Generate summaries at three levels using FLAN-T5  
- Display summaries in the interface  
- Download summaries as text files  

---

## How to Run

```bash
pip install -r requirements.txt
streamlit run app.py