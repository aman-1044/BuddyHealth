from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
import torch

# Load model and tokenizer once
model_name = "google/flan-t5-base"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSeq2SeqLM.from_pretrained(model_name)

def generate_response(task_type, user_input):
    """
    Generate a response from the FLAN-T5 model based on the task and user input.

    Parameters:
        task_type (str): Type of healthcare task (chat, qa, summarize, translate, symptom_checker, diet_advice, medication_info, mental_health, first_aid, preventive_care)
        user_input (dict): Input data relevant to the task

    Returns:
        str: Generated response text
    """

    if task_type == "chat":
        prompt = f"Respond as a compassionate healthcare assistant: {user_input.get('text', '')}"

    elif task_type == "qa":
        context = user_input.get("context", "")
        question = user_input.get("question", "")
        prompt = (
            f"Based on the following context, answer the medical question carefully:\n"
            f"Context: {context}\n"
            f"Question: {question}"
        )

    elif task_type == "summarize":
        text = user_input.get("text", "")
        prompt = f"Summarize the following medical text in simple language:\n{text}"

    elif task_type == "translate":
        text = user_input.get("text", "")
        prompt = f"Translate the following English medical text into French:\n{text}"

    elif task_type == "symptom_checker":
        symptoms = user_input.get("symptoms", "")
        prompt = (
            f"A patient reports the following symptoms: {symptoms}. "
            f"List possible medical conditions or advise next steps."
        )

    elif task_type == "diet_advice":
        condition = user_input.get("condition", "")
        prompt = f"What dietary and lifestyle advice would you give to a person with {condition}?"

    elif task_type == "medication_info":
        medication = user_input.get("medication", "")
        prompt = (
            f"Provide detailed information about the medication {medication}, "
            f"including uses, dosage, side effects, and precautions."
        )

    elif task_type == "mental_health":
        user_text = user_input.get("text", "")
        prompt = (
            f"The user says: {user_text}. "
            f"Provide empathetic mental health advice and supportive coping strategies."
        )

    elif task_type == "first_aid":
        emergency = user_input.get("emergency", "")
        prompt = (
            f"Explain step-by-step first aid instructions for the following emergency: {emergency}."
        )

    elif task_type == "preventive_care":
        profile = user_input.get("profile", "")
        prompt = (
            f"Based on this patient profile: {profile}, "
            f"suggest preventive care measures including screenings and vaccinations."
        )

    else:
        return "Sorry, I did not understand the requested task."

    # Tokenize input
    inputs = tokenizer(prompt, return_tensors="pt", truncation=True, padding=True)

    # Generate output with beam search for better quality
    with torch.no_grad():
        outputs = model.generate(
            **inputs,
            max_length=256,
            num_beams=4,
            early_stopping=True,
            no_repeat_ngram_size=3
        )

    # Decode and clean up output
    response = tokenizer.decode(outputs[0], skip_special_tokens=True).strip()

    return response