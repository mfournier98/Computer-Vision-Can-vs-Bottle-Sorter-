# Flowchart: Colab Training Notebook (AI-assisted code)

**File:** `bottle_classifier_colab.ipynb` · **AI tool:** Claude (Anthropic) · **Reviewed, run, and tested by:** our team

```mermaid
flowchart TD
    subgraph S1["① Setup & Data"]
        A["Import libraries<br/>check for GPU"] --> B["Load photos<br/>from Google Drive"]
        B --> C{"metal/ and plastic/<br/>folders found?"}
        C -- No --> C1["Stop:<br/>fix the zip"]
    end

    subgraph S2["② Train the CNN"]
        D["Random augmentation<br/>146 photos → ~2,190 variations"] --> E["ResNet-18 CNN<br/>pretrained, new 2-class output"]
        E --> F["Train 15 epochs<br/>on Colab T4 GPU"]
        F --> G["Save model weights<br/>+ settings file"]
    end

    subgraph S3["③ Test the Model"]
        H["Test on unseen<br/>cans, bottles & other items"] --> I{"Confidence<br/>≥ 60%?"}
        I -- Yes --> J["Metal or plastic"]
        I -- No --> K["Neither"]
    end

    subgraph S4["④ Prepare for the Jetson"]
        L["Export ONNX copy"] --> M["Check Jetson-style<br/>image processing matches"]
        M --> N(["Copy model<br/>to the Jetson"])
    end

    C -- Yes --> D
    G --> H
    J --> L
    K --> L

    classDef setup fill:#E3F2FD,stroke:#1E88E5,color:#0D47A1
    classDef train fill:#EDE7F6,stroke:#5E35B1,color:#311B92
    classDef test fill:#E8F5E9,stroke:#43A047,color:#1B5E20
    classDef deploy fill:#FFF3E0,stroke:#FB8C00,color:#E65100
    classDef stop fill:#FFEBEE,stroke:#E53935,color:#B71C1C
    classDef decision fill:#FFFDE7,stroke:#FBC02D,color:#5D4037

    class A,B setup
    class D,E,F,G train
    class H,J,K test
    class L,M,N deploy
    class C1 stop
    class C,I decision
```

### What each stage does

| Stage | What happens |
|---|---|
| **① Setup & Data** | Loads the libraries, confirms a GPU is available, and pulls the metal and plastic photos from Google Drive. |
| **② Train the CNN** | Randomly alters each photo every epoch, fine-tunes a pretrained ResNet-18, and saves the trained weights. |
| **③ Test the Model** | Runs the model on photos it has never seen; anything below 60% confidence is labeled "neither." |
| **④ Prepare for the Jetson** | Exports an ONNX copy, confirms the Jetson's OpenCV image processing gives the same answers, and lists the files to copy over. |
