# Text-to-Speech Model

A basic text-to-speech model implemented in PyTorch, fine-tuned on the LJSpeech-1.1 dataset.

## Project Structure

```
tts_model/
├── dataset.py          # Dataset loading and preprocessing
├── model.py            # TTS model architecture
├── text_processor.py   # Text preprocessing and tokenization
├── train.py            # Training script
├── inference.py        # Inference/synthesis script
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Extract the LJSpeech dataset (already done):
```bash
tar -xjf "C:\Users\amnee\Downloads\LJSpeech-1.1.tar.bz2"
```

## Training

Run the training script:
```bash
cd tts_model
python train.py
```

This will:
- Load the LJSpeech dataset
- Train the model for 50 epochs
- Save checkpoints to the `checkpoints/` directory
- Save the best model based on validation loss

## Inference

Synthesize speech from text:
```bash
python inference.py --text "Hello, this is a test of the text to speech system." --output output.wav
```

## Model Architecture

The model consists of:
1. **Text Encoder**: Character embedding + convolutional layers + BiLSTM
2. **Mel Decoder**: Prenet + LSTM decoder with attention to encoder output
3. **PostNet**: 5-layer convolutional network for mel spectrogram refinement

## Dataset

- **LJSpeech-1.1**: 13,100 short audio clips of a single speaker
- Sample rate: 22,050 Hz
- Total duration: ~24 hours
- Format: WAV files with text transcripts

## Notes

- This is a simplified TTS implementation for educational purposes
- For production use, consider using more advanced architectures like Tacotron 2 or VITS
- The Griffin-Lim vocoder used here is basic; for better quality, use a neural vocoder like WaveNet or HiFi-GAN