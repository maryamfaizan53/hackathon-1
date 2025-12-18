# Chapter 6.1: Natural Language Understanding for Robots

**Module 6: Conversational Robotics**

---

## Introduction to Robot NLU

Natural Language Understanding (NLU) enables robots to comprehend human language, transforming spoken or written instructions into structured representations that drive robotic actions. For humanoid robots operating alongside humans, NLU is essential for natural, intuitive interaction. Understanding how robots process language—from speech recognition to semantic parsing to intent classification—is fundamental for building conversational robotic systems.

## What is NLU for Robotics?

### NLU Overview

Natural Language Understanding in robotics involves:

- **Speech Recognition**: Convert audio to text (ASR)
- **Intent Classification**: Determine user's goal ("fetch", "navigate", "grasp")
- **Slot Filling**: Extract parameters ("red cup", "kitchen table")
- **Semantic Parsing**: Map language to executable commands
- **Grounding**: Link language to objects in the environment
- **Disambiguation**: Resolve ambiguous references
- **Dialogue Context**: Track conversation state over time

### Why NLU Matters for Humanoid Robots

Humanoid robots must interact naturally with humans:

- **Accessibility**: Non-expert users can instruct robots
- **Flexibility**: Handle varied phrasings of the same command
- **Efficiency**: Faster than GUI or programming
- **Social Acceptance**: More natural human-robot collaboration
- **Context Awareness**: Understand implicit references and context

### NLU vs. General NLP

**General NLP**:
- Web text, documents, conversations
- Focus on understanding and generation
- No physical grounding

**Robot NLU**:
- Task-oriented, action-focused language
- Grounded in physical world (objects, locations, actions)
- Real-time, low-latency requirements
- Handles spatial language ("left", "near", "above")
- Must handle speech (noisy, accented, informal)

## NLU Pipeline Architecture

### Traditional Pipeline

```
Speech → ASR → Text → Intent Classifier
                           ↓
                      Slot Filler
                           ↓
                    Semantic Parser
                           ↓
                    Symbol Grounder
                           ↓
                    Action Planner
```

### End-to-End Approach

```
Speech/Text → Large Language Model → Structured Action
```

Modern systems increasingly use LLMs to collapse the pipeline.

## Speech Recognition (ASR)

### Automatic Speech Recognition

Convert audio waveforms to text:

**Traditional ASR**:
- Acoustic Model: Audio → phonemes
- Language Model: Phoneme sequence → words
- Decoder: Find most likely word sequence

**Modern ASR** (End-to-End):
- Wav2Vec 2.0: Self-supervised audio pre-training
- Whisper: Transformer-based, multilingual
- Conformer: Convolution + Transformer

### Whisper Integration

```python
import whisper

# Load Whisper model
model = whisper.load_model("base")  # Options: tiny, base, small, medium, large

# Transcribe audio from microphone
def transcribe_audio(audio_file_path):
    result = model.transcribe(audio_file_path, language="en")
    transcription = result["text"]
    confidence = result.get("confidence", None)

    print(f"Transcription: {transcription}")
    return transcription

# Real-time streaming (using sounddevice)
import sounddevice as sd
import numpy as np

def listen_and_transcribe():
    """Listen to microphone and transcribe speech."""
    sample_rate = 16000
    duration = 5  # seconds

    print("Listening...")
    audio = sd.rec(int(duration * sample_rate), samplerate=sample_rate, channels=1, dtype='float32')
    sd.wait()

    # Save to temp file
    import scipy.io.wavfile as wav
    wav.write("temp_audio.wav", sample_rate, audio)

    # Transcribe
    transcription = transcribe_audio("temp_audio.wav")
    return transcription
```

### Challenges in Robot ASR

- **Environmental Noise**: Motors, fans, ambient sounds
- **Distance**: Far-field microphones vs. close-talk
- **Accents and Dialects**: Diverse user populations
- **Domain-Specific Vocabulary**: Robot commands, object names
- **Real-Time Constraints**: Low latency for responsive interaction

## Intent Classification

### Understanding User Goals

Intent classification identifies the high-level action:

**Common Robot Intents**:
- **Navigate**: "Go to the kitchen", "Move forward"
- **Manipulate**: "Pick up the cup", "Place it on the table"
- **Query**: "Where is the remote?", "What time is it?"
- **Follow**: "Follow me", "Come here"
- **Stop**: "Stop", "Cancel", "Abort"

### Classical Intent Classification

```python
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

# Training data
commands = [
    ("go to the kitchen", "navigate"),
    ("move to the bedroom", "navigate"),
    ("pick up the cup", "manipulate"),
    ("grab the bottle", "manipulate"),
    ("where is the remote", "query"),
    ("stop moving", "stop"),
]

texts, labels = zip(*commands)

# Feature extraction
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(texts)

# Train classifier
classifier = LogisticRegression()
classifier.fit(X, labels)

# Predict intent
def classify_intent(text):
    features = vectorizer.transform([text])
    intent = classifier.predict(features)[0]
    confidence = classifier.predict_proba(features).max()
    return intent, confidence

# Example
intent, conf = classify_intent("navigate to the living room")
print(f"Intent: {intent}, Confidence: {conf:.2f}")
```

### Neural Intent Classification

```python
from transformers import pipeline

# Use pre-trained BERT for zero-shot classification
classifier = pipeline("zero-shot-classification", model="facebook/bart-large-mnli")

candidate_labels = ["navigate", "manipulate", "query", "stop", "follow"]

def classify_intent_llm(text):
    result = classifier(text, candidate_labels)
    intent = result['labels'][0]
    confidence = result['scores'][0]
    return intent, confidence

# Example
intent, conf = classify_intent_llm("bring me the red cup from the kitchen")
print(f"Intent: {intent}, Confidence: {conf:.2f}")
```

## Slot Filling and Entity Extraction

### Extracting Command Parameters

Slot filling identifies specific entities in the command:

**Common Slots for Robotics**:
- **Object**: "red cup", "laptop", "bottle"
- **Location**: "kitchen", "table", "shelf"
- **Recipient**: "me", "person in blue shirt"
- **Quantity**: "two", "all", "three bottles"
- **Attribute**: "red", "large", "metal"

### Named Entity Recognition (NER)

```python
from transformers import pipeline

# NER pipeline
ner_pipeline = pipeline("ner", model="dbmdz/bert-large-cased-finetuned-conll03-english")

def extract_entities(text):
    entities = ner_pipeline(text)

    # Group tokens into entities
    grouped_entities = []
    current_entity = None

    for entity in entities:
        if entity['entity'].startswith('B-'):  # Begin entity
            if current_entity:
                grouped_entities.append(current_entity)
            current_entity = {
                'type': entity['entity'][2:],  # Remove B- prefix
                'text': entity['word'],
                'score': entity['score']
            }
        elif entity['entity'].startswith('I-') and current_entity:  # Inside entity
            current_entity['text'] += entity['word'].replace('##', '')  # Handle subwords

    if current_entity:
        grouped_entities.append(current_entity)

    return grouped_entities

# Example
text = "Pick up the red cup from the kitchen table"
entities = extract_entities(text)
for entity in entities:
    print(f"{entity['type']}: {entity['text']}")
```

### Custom Slot Filling for Robotics

```python
import spacy

# Load SpaCy model
nlp = spacy.load("en_core_web_sm")

# Custom entity ruler for robotics domain
ruler = nlp.add_pipe("entity_ruler", before="ner")

# Define robot-specific patterns
patterns = [
    {"label": "OBJECT", "pattern": [{"LOWER": "cup"}]},
    {"label": "OBJECT", "pattern": [{"LOWER": "bottle"}]},
    {"label": "OBJECT", "pattern": [{"LOWER": "remote"}]},
    {"label": "LOCATION", "pattern": [{"LOWER": "kitchen"}]},
    {"label": "LOCATION", "pattern": [{"LOWER": "table"}]},
    {"label": "LOCATION", "pattern": [{"LOWER": "shelf"}]},
    {"label": "COLOR", "pattern": [{"LOWER": "red"}]},
    {"label": "COLOR", "pattern": [{"LOWER": "blue"}]},
]

ruler.add_patterns(patterns)

def extract_robot_slots(text):
    doc = nlp(text)
    slots = {}

    for ent in doc.ents:
        if ent.label_ in ["OBJECT", "LOCATION", "COLOR"]:
            if ent.label_ not in slots:
                slots[ent.label_] = []
            slots[ent.label_].append(ent.text)

    return slots

# Example
text = "Bring the red cup from the kitchen table"
slots = extract_robot_slots(text)
print(slots)  # {'OBJECT': ['cup'], 'COLOR': ['red'], 'LOCATION': ['kitchen', 'table']}
```

## Semantic Parsing

### Language to Formal Representation

Semantic parsing converts natural language to structured representations:

**Logical Form**:
```
"Pick up the red cup" →
pick_up(object=cup(color=red))
```

**Frame-Based**:
```
{
  "action": "pick_up",
  "object": {
    "type": "cup",
    "attributes": {"color": "red"}
  }
}
```

**Executable Code**:
```python
robot.pick_up(
    find_object(type="cup", color="red")
)
```

### LLM-Based Semantic Parsing

```python
from openai import OpenAI

client = OpenAI(api_key="your-api-key")

def parse_command_to_json(text):
    """Use GPT to convert natural language to structured command."""

    prompt = f"""Convert the following robot command to JSON format:

Command: "{text}"

Output JSON with these fields:
- action: (navigate, pick_up, place, query, stop)
- object: (object description or null)
- location: (location description or null)
- attributes: (dictionary of attributes)

Example:
Command: "Pick up the red cup from the table"
JSON:
{{
  "action": "pick_up",
  "object": "cup",
  "location": "table",
  "attributes": {{"color": "red"}}
}}

Now convert the command above:
"""

    response = client.chat.completions.create(
        model="gpt-4",
        messages=[
            {"role": "system", "content": "You are a robot command parser."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.0
    )

    json_output = response.choices[0].message.content
    import json
    return json.loads(json_output)

# Example
command = "Navigate to the kitchen and pick up the blue bottle"
parsed = parse_command_to_json(command)
print(parsed)
```

## Language Grounding

### Linking Language to Perception

Grounding connects linguistic descriptions to perceived objects:

**Visual Grounding**:
```
"red cup" + Camera Image → Bounding box of cup
```

**Spatial Grounding**:
```
"on the table" + 3D Scene → 3D coordinates
```

**Temporal Grounding**:
```
"after picking up the cup" + Action history → Time step
```

### Object Grounding with Vision Models

```python
from transformers import CLIPProcessor, CLIPModel
import torch
from PIL import Image

# Load CLIP model
model = CLIPModel.from_pretrained("openai/clip-vit-base-patch32")
processor = CLIPProcessor.from_pretrained("openai/clip-vit-base-patch32")

def ground_object_in_image(image_path, object_descriptions):
    """
    Find which object description best matches regions in the image.

    Args:
        image_path: Path to image
        object_descriptions: List of text descriptions (e.g., ["red cup", "blue bottle"])

    Returns:
        Best matching description and score
    """
    image = Image.open(image_path)

    # Encode image and text
    inputs = processor(
        text=object_descriptions,
        images=image,
        return_tensors="pt",
        padding=True
    )

    outputs = model(**inputs)
    logits_per_image = outputs.logits_per_image
    probs = logits_per_image.softmax(dim=1)

    # Get best match
    best_idx = probs.argmax().item()
    best_match = object_descriptions[best_idx]
    confidence = probs[0, best_idx].item()

    return best_match, confidence

# Example
objects = ["red cup on table", "blue bottle on shelf", "laptop on desk"]
match, conf = ground_object_in_image("scene.jpg", objects)
print(f"Best match: {match} (confidence: {conf:.2f})")
```

### Spatial Relationship Understanding

```python
def parse_spatial_relationships(text):
    """Extract spatial relationships from language."""

    # Simple rule-based parser
    spatial_prepositions = {
        "on": "ON_TOP",
        "above": "ABOVE",
        "below": "BELOW",
        "left of": "LEFT",
        "right of": "RIGHT",
        "near": "NEAR",
        "in": "INSIDE",
        "next to": "ADJACENT"
    }

    for prep, relation in spatial_prepositions.items():
        if prep in text.lower():
            # Extract object and reference
            parts = text.lower().split(prep)
            if len(parts) == 2:
                obj = parts[0].strip().split()[-1]  # Last word before prep
                ref = parts[1].strip().split()[0]   # First word after prep

                return {
                    "object": obj,
                    "relation": relation,
                    "reference": ref
                }

    return None

# Example
spatial = parse_spatial_relationships("Pick up the cup on the table")
print(spatial)  # {'object': 'cup', 'relation': 'ON_TOP', 'reference': 'table'}
```

## Dialogue Management

### Stateful Conversation

Track context across multi-turn interactions:

```python
class DialogueManager:
    def __init__(self):
        self.context = {
            "last_intent": None,
            "last_objects": [],
            "last_location": None,
            "conversation_history": []
        }

    def update_context(self, intent, slots):
        """Update dialogue state with new information."""
        self.context["last_intent"] = intent

        if "OBJECT" in slots:
            self.context["last_objects"] = slots["OBJECT"]

        if "LOCATION" in slots:
            self.context["last_location"] = slots["LOCATION"][0]

        self.context["conversation_history"].append({
            "intent": intent,
            "slots": slots
        })

    def resolve_reference(self, text):
        """Resolve pronouns and references using context."""
        text_lower = text.lower()

        # Resolve "it" to last mentioned object
        if "it" in text_lower and self.context["last_objects"]:
            resolved_text = text_lower.replace("it", self.context["last_objects"][0])
            return resolved_text

        # Resolve "there" to last mentioned location
        if "there" in text_lower and self.context["last_location"]:
            resolved_text = text_lower.replace("there", self.context["last_location"])
            return resolved_text

        return text

    def get_context(self):
        return self.context

# Example usage
dm = DialogueManager()

# Turn 1: "Pick up the red cup"
intent1 = "pick_up"
slots1 = {"OBJECT": ["cup"], "COLOR": ["red"]}
dm.update_context(intent1, slots1)

# Turn 2: "Place it on the table"
text2 = "Place it on the table"
resolved_text = dm.resolve_reference(text2)  # "Place cup on the table"
print(f"Resolved: {resolved_text}")
```

## Error Handling and Clarification

### Handling Ambiguity

```python
def handle_ambiguous_command(command, dm):
    """Handle ambiguous or underspecified commands."""

    # Check for missing critical information
    required_slots = {
        "pick_up": ["OBJECT"],
        "navigate": ["LOCATION"],
        "place": ["OBJECT", "LOCATION"]
    }

    intent, _ = classify_intent_llm(command)
    slots = extract_robot_slots(command)

    missing_slots = []
    if intent in required_slots:
        for required in required_slots[intent]:
            if required not in slots:
                missing_slots.append(required)

    if missing_slots:
        # Ask clarifying question
        return ask_clarification(intent, missing_slots)

    return None  # No clarification needed

def ask_clarification(intent, missing_slots):
    """Generate clarifying question."""
    questions = {
        "OBJECT": "Which object would you like me to manipulate?",
        "LOCATION": "Where should I go?",
        "COLOR": "What color is the object?"
    }

    slot = missing_slots[0]
    return questions.get(slot, "Could you provide more details?")

# Example
command = "Pick it up"  # Ambiguous - no object specified
clarification = handle_ambiguous_command(command, DialogueManager())
if clarification:
    print(f"Clarification needed: {clarification}")
```

## Real-Time NLU System

### Complete Integration

```python
class RobotNLU:
    def __init__(self):
        self.dialogue_manager = DialogueManager()
        self.whisper_model = whisper.load_model("base")

    def process_speech(self, audio_file):
        """Complete NLU pipeline from speech to structured command."""

        # 1. ASR: Speech → Text
        transcription = self.whisper_model.transcribe(audio_file)["text"]
        print(f"Heard: {transcription}")

        # 2. Resolve references using dialogue context
        resolved_text = self.dialogue_manager.resolve_reference(transcription)

        # 3. Intent classification
        intent, intent_conf = classify_intent_llm(resolved_text)

        # 4. Slot filling
        slots = extract_robot_slots(resolved_text)

        # 5. Check for ambiguity
        clarification = handle_ambiguous_command(resolved_text, self.dialogue_manager)
        if clarification:
            return {"status": "clarification", "message": clarification}

        # 6. Update dialogue context
        self.dialogue_manager.update_context(intent, slots)

        # 7. Return structured command
        return {
            "status": "success",
            "transcription": transcription,
            "intent": intent,
            "confidence": intent_conf,
            "slots": slots
        }

# Usage
nlu = RobotNLU()
result = nlu.process_speech("command_audio.wav")
print(result)
```

## Best Practices

### Robust NLU Design

- **Multimodal Confirmation**: Show visual feedback (highlight object)
- **Confidence Thresholds**: Ask for confirmation on low-confidence predictions
- **Error Recovery**: Graceful handling of misrecognition
- **User Feedback**: Learn from corrections
- **Domain Adaptation**: Fine-tune on robot-specific vocabulary

### Performance Optimization

- **Model Selection**: Balance accuracy vs. latency
- **Caching**: Pre-compute frequent commands
- **Streaming ASR**: Process speech incrementally
- **GPU Acceleration**: Use GPU for transformer models
- **Quantization**: Reduce model size for edge deployment

## Summary

Natural Language Understanding is the foundation of conversational robotics, enabling humanoid robots to comprehend and act on human instructions. From speech recognition through intent classification to semantic parsing and grounding, each component of the NLU pipeline transforms unstructured language into actionable robot commands. Modern LLM-based approaches simplify this pipeline while improving generalization. Understanding NLU—its components, challenges, and best practices—is essential for building robots that interact naturally and effectively with humans in everyday environments.

---

**Previous**: [Module 5 Capstone](../module-5-vla/08-capstone.md) | **Next**: [Chapter 6.2: Dialogue Management](./02-dialogue.md)

:::info
This chapter was generated using the robotics-textbook-writer agent with a focus on technical accuracy and practical NLU implementation for intermediate-level learners in humanoid robotics.
:::
