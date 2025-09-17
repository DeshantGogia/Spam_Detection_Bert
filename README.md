# Spam or Not Spam Classifier

A machine learning project that uses BERT (Bidirectional Encoder Representations from Transformers) to classify text messages as spam or not spam. The project includes a trained model and a Streamlit web application for real-time predictions.
<img width="748" height="525" alt="Screenshot 2025-09-01 202146" src="https://github.com/user-attachments/assets/85eecabe-9675-4078-be77-02a9643af3cd" />
<img width="743" height="517" alt="Screenshot 2025-09-01 202433" src="https://github.com/user-attachments/assets/6093b0f6-c6ea-471c-8e28-418ecbc20ac4" />
## Features

- **BERT-based Classification**: Uses pre-trained BERT model for high-accuracy text classification
- **Interactive Web App**: Streamlit-based user interface for easy testing
- **Model Training**: a tensorflow model with a keras dropout layer and a sigmoid activation layer, trained the model on training data.
- **Performance Metrics**: performed well on test data with 0.91 accuracy and 0.91 f1 score and precision.

## Project Structure

```
spam_or_not_spam/
├── dataset/
│   └── spam.csv                 # Training dataset
├── saved_model/                 # Trained model files
│   ├── assets/
│   ├── variables/
│   └── saved_model.pb
├── training/
│   └── SpamOrNotSpam.ipynb     # Training notebook
├── streamlit_app.py            # Web application
├── requirements.txt            # Python dependencies
└── README.md                   # This file
```

## Installation

1. Clone the repository:
```bash
git clone https://github.com/DeshantGogia/Spam_Detection_Bert.git
cd Spam_Detection_Bert
```

2. Install the required dependencies:
```bash
pip install -r requirements.txt
```

3. Train the model (required before running the app):
```bash
# Run the training notebook to generate the model
jupyter notebook training/SpamOrNotSpam.ipynb
# Or run the training cells in your preferred environment
```

## Usage

### Running the Web Application

**Note**: You must train the model first (see Installation step 3) before running the web app.

To run the Streamlit web application:

```bash
streamlit run streamlit_app.py
```

The application will open in your browser where you can:
- Enter any text message
- Get instant spam/not spam classification
- View confidence scores

### Model Training

The training process is documented in the Jupyter notebook `training/SpamOrNotSpam.ipynb`. The notebook includes:

1. **Data Exploration**: Analysis of the spam dataset
2. **Data Preprocessing**: Balancing the dataset and preparing features
3. **Model Architecture**: BERT-based neural network design
4. **Training**: Model training with evaluation metrics
5. **Evaluation**: Performance analysis with confusion matrix and classification report

## Model Performance

The trained model achieves:
- **Accuracy**: 91.4%
- **Precision**: 91.9%
- **Recall**: 90.9%
- **F1-Score**: 91.4%

## Dataset

The model is trained on a balanced dataset of spam and ham (non-spam) messages. The dataset includes:
- Spam messages: 747 samples
- Ham messages: 747 samples (downsampled for balance)

## Technical Details

- **Framework**: TensorFlow 2.x
- **Pre-trained Model**: BERT (bert_en_uncased_L-12_H-768_A-12)
- **Text Preprocessing**: BERT tokenizer
- **Architecture**: BERT encoder + Dense layer with dropout
- **Optimizer**: Adam
- **Loss Function**: Binary cross-entropy

## Requirements

- Python 3.7+
- TensorFlow 2.13+
- Streamlit 1.28+
- Other dependencies listed in `requirements.txt`

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

This project is open source and available under the [MIT License](LICENSE).

## Acknowledgments

- TensorFlow Hub for the pre-trained BERT model
- Streamlit for the web application framework
- The original dataset providers
