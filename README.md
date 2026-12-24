# Drone-Based Object Detection Using YOLO

A computer vision project focused on detecting people and vehicles in drone imagery using YOLO-based object detection models.

The project explores the training, evaluation, and comparison of YOLO11s and YOLO26s models across different dataset configurations.

## Project Overview

This project aims to detect two object categories in aerial images and video footage:

- **Vehicle**
- **Person**

The models identify objects by generating bounding boxes and confidence scores.

The study includes dataset preparation, annotation review, model training, performance evaluation, and visual inference experiments.

## Project Objectives

- Detect people and vehicles in drone imagery.
- Prepare and organize annotated aerial image datasets.
- Train YOLO11s and YOLO26s models under different dataset configurations.
- Evaluate model performance using object detection metrics.
- Compare training and validation results.
- Test trained models on drone video footage.

## Technologies

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Ultralytics YOLO | Object detection and model training |
| YOLO11s | Object detection model |
| YOLO26s | Object detection model |
| OpenCV | Image and video processing |
| NumPy | Numerical operations |
| Pandas | Data analysis |
| Matplotlib | Visualization |
| PyTorch | Deep learning framework |
| Google Colab | Model training environment |
| LabelImg | Image annotation |

## Dataset and Classes

The project uses aerial imagery from multiple dataset sources and configurations.

The datasets were prepared and organized into training and validation subsets.

### Class Mapping

| Class ID | Class Name |
|---|---|
| 0 | Vehicle |
| 1 | Person |

Dataset preparation included annotation inspection, class-label consistency checks, and dataset organization.

The complete datasets are not included in this repository because of their size and source considerations.

## Methodology

The project follows these main stages:

1. Dataset collection and preparation.
2. Image annotation and label inspection.
3. Dataset organization into training and validation subsets.
4. YOLO11s and YOLO26s model training.
5. Model evaluation using validation metrics.
6. Visual comparison of detection outputs.
7. Video inference experiments.

## Project Workflow

```mermaid
flowchart TD
    A[Drone Image and Video Data] --> B[Dataset Preparation]
    B --> C[Annotation and Label Validation]
    C --> D[Train and Validation Split]
    D --> E[YOLO11s Training]
    D --> F[YOLO26s Training]
    E --> G[Model Evaluation]
    F --> G
    G --> H[Performance Comparison]
    H --> I[Visual Detection Results]
    I --> J[Video Inference]
```

## Model Training and Comparison

Two model architectures were investigated:

- YOLO11s
- YOLO26s

Experiments were conducted using different dataset configurations, including smaller and expanded datasets.

The training process used Google Colab with GPU acceleration.

### Training Configuration

One documented YOLO11s experiment used the following configuration:

| Parameter | Value |
|---|---|
| Model | YOLO11s |
| Epochs | 60 |
| Image Size | 960 × 960 |
| Batch Size | 16 |
| Optimizer | Auto |
| Pretrained Weights | Enabled |
| Validation | Enabled |

Other experiments used different dataset configurations. Their individual settings should be evaluated separately.

## Evaluation Metrics

Model performance was examined using the following metrics:

- **Precision:** Measures the proportion of predicted positive detections that are correct.
- **Recall:** Measures the proportion of actual objects successfully detected.
- **mAP@50:** Mean Average Precision at an IoU threshold of 0.50.
- **mAP@50-95:** Mean Average Precision averaged across multiple IoU thresholds.
- **Loss:** Used to monitor training and validation behavior.

## Results and Visualizations

The repository includes selected training and detection visualizations from YOLO11s and YOLO26s experiments.

### YOLO11s

**Training Results**

![YOLO11s Training Results](results/yolo11s_training_results.png)

**Detection Examples**

![YOLO11s Detection Examples](results/yolo11s_detection_examples.png)

### YOLO26s

**Training Results**

![YOLO26s Training Results](results/yolo26s_training_results.png)

**Detection Examples**

![YOLO26s Detection Examples](results/yolo26s_detection_examples.png)

These visualizations illustrate training behavior and example detection outputs. They should not be interpreted as a direct quantitative comparison across all experiments.

## Project Structure

```text
drone-object-detection-yolo/
│
├── results/
│   ├── yolo11s_training_results.png
│   ├── yolo11s_detection_examples.png
│   ├── yolo26s_training_results.png
│   └── yolo26s_detection_examples.png
│
├── README.md
├── requirements.txt
└── .gitignore
```

## Installation

Clone the repository:

```bash
git clone https://github.com/yagmuralp-maker/drone-object-detection-yolo.git
cd drone-object-detection-yolo
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Usage

The repository currently presents selected project results and documentation.

To reproduce the experiments, the corresponding datasets, trained model weights, and training configuration files are required.

These files are not included in the repository.

## Limitations and Future Work

Potential future improvements include:

- Expanding and diversifying the aerial image datasets.
- Conducting additional experiments with YOLO26s.
- Improving annotation consistency.
- Evaluating models under different environmental conditions.
- Performing more comprehensive quantitative comparisons.
- Further testing on drone video footage.

## Notes

This project was developed as a computer vision and object detection study.

The repository presents selected project materials and visual results. Dataset files and trained model weights are kept separately.
