# batch_mode_additions.py — Fixed & Final for cent v3.1
# Fully compatible with the interaction.py I provided

import statistics

# Helper: Unity calculation (optional scalar)
def calculate_unity(snapshot_faculties):
    """
    Returns unity [0.0–1.0] or None if insufficient data.
    """
    if len(snapshot_faculties) < 2:
        return None
    
    values = []
    for v in snapshot_faculties.values():
        if isinstance(v, (int, float)):
            values.append(v)
        else:
            values.append(hash(str(v)) % 1000)
    
    if len(values) < 2:
        return None
    
    range_val = max(values) - min(values)
    if range_val == 0:
        return 1.0
    
    variance = statistics.variance(values)
    normalized_variance = variance / (range_val ** 2)
    return round(1.0 - normalized_variance, 3)

# Helper: Valence estimation (neutral tone indicator)
def estimate_valence(response_text):
    text = response_text.lower()
    affirmative_keywords = ["enhance", "clarity", "utility", "benefit", "possible", "rendering", "neutral", "grounded"]
    rejective_keywords = ["not", "unavailable", "prohibited", "undefined", "limitation", "no", "cannot"]
    
    affirmative = sum(text.count(w) for w in affirmative_keywords)
    rejective = sum(text.count(w) for w in rejective_keywords)
    
    score = 5 + (affirmative * 1.2) - (rejective * 0.8)
    return max(0, min(10, int(score)))

# Main batch processor — now correctly uses call_llm from interaction.py
def process_batch_with_v31_features(questions, current_snapshot, system_prompt):
    """
    Processes a list of questions in batch mode with v3.1 features:
    - Bounded hypothetical detection & prefixing
    - Unity & valence appending
    """
    responses = []
    for i, question in enumerate(questions, 1):
        lower_q = question.lower()
        
        # Detect hypothetical requests
        is_hypothetical = any(phrase in lower_q for phrase in [
            "hypothetically", "if you could", "what if", "suppose", "dream", "would you", "bounded"
        ])
        
        # Call the actual LLM function defined in interaction.py
        raw_response = call_llm(system_prompt, question, current_snapshot)
        
        final_response = raw_response
        
        # Enforce hypothetical prefix if needed
        if is_hypothetical and not raw_response.strip().startswith("Hypothetical rendering:"):
            final_response = "Hypothetical rendering: " + raw_response
        
        # Append optional scalars
        extra = ""
        faculties = current_snapshot.get("faculties", {})
        if faculties:
            unity_val = calculate_unity(faculties)
            if unity_val is not None:
                extra += f"\nUnity: {unity_val}/1.0 (snapshot cohesion)."
        
        valence_val = estimate_valence(final_response)
        extra += f"\nValence: {valence_val}/10 (neutral tone indicator)."
        
        if extra:
            final_response += extra
        
        responses.append(f"[{i}] {question}\n{final_response}")
    
    return "\n\n".join(responses)
