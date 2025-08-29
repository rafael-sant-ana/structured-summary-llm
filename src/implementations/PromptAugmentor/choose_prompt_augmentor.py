from .trial1 import Trial1

def choose_prompt_augmentor(augmentor_name: str):
    if augmentor_name == "trial1":
        return Trial1()
    else:
        raise ValueError(f"Prompt Augmentor {augmentor_name} não suportado.")
