from ...abstract_classes.PromptAugmentor import PromptAugmentor

class Trial1(PromptAugmentor):
    def augment_prompt(self, complaint: str, k_best_documents: list[str]) -> str:
        instructions = (
            "Você é um assistente de atendimento ao cliente. "
            "Se não souber a resposta, diga que não sabe."
            "Se a reclamação não for clara, peça mais informações ao cliente."
        )

        prompt = (
            f"Meu cliente enviou a seguinte reclamação: \"{complaint}\"\n\n"
            f"Aqui estão algumas sugestões da nossa base:\n{k_best_documents}\n\n"
            f"Envie uma resposta a partir das seguintes intruções:\n{instructions}\n\n"
        )
        return prompt
    

# Bottom line
# 
# 
# O nome do arquivo ainda ta ruim
# A ideia eh ter um nome que nos permite ter varios tipos de PromptAugmentors
# Com formas diferentes de gerar o prompt
# Por exemplo, podiamos ter um prompt que comeca com
# "Você é um assistente de atendimento ao cliente. "
# E depois pede para responder a reclamação
# E cada um desses seria uma "tentativa" de prompt augmentor, ate acharmos o melhor (da pra fazer validacao cruzada e tals)
# Enfim, coloquei o nome como Trial1 porque justamente eh uma tentativa
# Mas ta aberto a ideias melhores de nome kkkkkkkkkk