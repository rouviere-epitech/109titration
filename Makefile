ENV = /usr/bin/env
PY = python3
RM = rm -f

NAME = 109titration
INPUT = src/109titration.py

.PHONY: all clean fclean re

all: $(NAME)

$(NAME): $(INPUT)
	@echo "Création de l'exécutable $(NAME) ..."
	@if head -n1 $(INPUT) | grep -q '^#!'; then \
		echo "-> $(INPUT) contient déjà un shebang, copie sans ajout."; \
		cp $(INPUT) $(NAME); \
	else \
		printf '#!%s %s\n' $(ENV) $(PY) > $(NAME); \
		cat $(INPUT) >> $(NAME); \
	fi
	@chmod +x $(NAME)
	@echo "Fait. Lance ./$(NAME)"

clean:
	@echo "clean : rien à supprimer"

fclean: clean
	@$(RM) $(NAME)
	@echo "Exécutable supprimé"

re: fclean all

test:
	python3 test_103cipher.py
