def posterior_error_rate(error_rate,detection_rate,false_positive_rate):
    if not (
        0.0 <= error_rate <= 1.0
        and 0.0 <= detection_rate <= 1.0
        and 0.0 <= false_positive_rate <= 1.0
    ):
        return None

    true_positives = error_rate*detection_rate
    false_positives = (1-error_rate)*false_positive_rate
    total_probability = true_positives + false_positives
    if total_probability == 0.0:
        return None
    
    return total_probability

print(posterior_error_rate(0.20, 0.80, 0.10))