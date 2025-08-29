from .AtendimentoCSV import AtendimentoCSV


def get_default_data_fetcher():
    return AtendimentoCSV()