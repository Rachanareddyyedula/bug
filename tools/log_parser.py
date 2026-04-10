def extract_errors(logs):
    lines = logs.split("\n")
    errors = [l for l in lines if "ERROR" in l or "Exception" in l]
    return errors