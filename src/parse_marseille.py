# parse_marseille.py
from config import get_paths
from parser import parser_dossier_html


commune = "Marseille"
paths = get_paths(commune)
parser_dossier_html(commune, paths["html"], paths["excel"])