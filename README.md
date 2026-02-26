# Attacking DGA Classifiers (DomainGAN)

An advanced neural network implementation designed to generate synthetic, adversarial Domain Generation Algorithm (DGA) domain names. This repository serves as a practical replication of the architecture proposed in the research paper *[DomainGAN: Generating Adversarial Examples to Attack Domain Generation Algorithm Classifiers](https://arxiv.org/pdf/1911.06285.pdf)*.

## 🧠 Overview

Domain Generation Algorithms (DGAs) are frequently utilized by malware (such as botnets and ransomware) to periodically generate large numbers of domain names, establishing resilient Command and Control (C2) communication channels. 

This project explores the offensive side of this cybersecurity challenge by utilizing Deep Learning. By training a Generative Adversarial Network (GAN) on benign domains (Alexa Top Domains), we can successfully generate synthetic, highly evasive domain names that structurally mimic real human-readable traffic while remaining inherently pseudorandom.

## 🏗️ Architecture

The model architecture relies on a specialized Sequence-to-Sequence approach divided into three core components:

1. **The Sequence Autoencoder**
   - **Encoder**: Compresses character-level one-hot encoded domain strings `(20, 39)` into a dense, continuous latent space representation using parallel 1D Convolutional layers.
   - **Decoder**: Reconstructs the original sequence from the latent vector, mapping the continuous representation back to discrete character probabilities using Softmax.
   
2. **The Discriminator**
   - Built on top of the pre-trained Encoder, the Discriminator acts as a binary classifier. It is tasked with distinguishing between mathematically genuine (benign) domains and our synthetic adversarial domains.

3. **The Generator (Adversarial Network)**
   - Takes a random Gaussian noise vector and feeds it through dense layers into the Decoder. It is trained antagonistically against the Discriminator, adjusting its weights solely to maximize the Discriminator's error rate. When the Discriminator's accuracy settles near 50%, the Generator has reached optimal equilibrium.

## 📁 Repository Structure

```text
├── data/
│   └── alexa_domains.txt     # The training dataset of benign domains
├── src/
│   ├── encoder.py            # Convolutional Encoder architecture
│   ├── decoder.py            # Convolutional Decoder architecture
│   ├── autoencoder.py        # Seq2Seq Autoencoder assembly
│   ├── discriminator.py      # Binary classifier architecture
│   ├── generator.py          # Adversarial Generator architecture
│   ├── adversarial.py        # Complete GAN assembly
│   └── trainer.py            # Core training loops and batch processing
├── notebooks/
│   └── Model.ipynb           # The master execution environment
├── model/
│   └── GAN_Models/           # Saved architecture schemas and model weights
└── README.md
```

## 🚀 Getting Started

### Prerequisites
The environment requires Python 3.x and the following core dependencies:
- `tensorflow`
- `keras`
- `pandas`
- `numpy`
- `scikit-learn`
- `jiwer`

### Execution
The entire pipeline is consolidated for ease of use in the Jupyter Notebook environment. 

1. Install dependencies via `pip install -r requirements.txt`
2. Open `notebooks/Model.ipynb`
3. Execute the cells sequentially. The notebook will automatically handle data tokenization, pre-train the autoencoder, execute the adversarial training loop, and output a sample of the generated DGA domains.

## 📚 Citation

This project is a code implementation based on the following research:

```bibtex
@misc{corley2020domaingan,
      title={DomainGAN: Generating Adversarial Examples to Attack Domain Generation Algorithm Classifiers}, 
      author={Isaac Corley and Jonathan Lwowski and Justin Hoffman},
      year={2020},
      eprint={1911.06285},
      archivePrefix={arXiv},
      primaryClass={cs.LG}
}
```
