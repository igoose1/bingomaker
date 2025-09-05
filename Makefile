grid.pdf: bingo.py tasks.txt
	uv run bingo.py \
		--title "Бинго в ЮВА" \
		--subtitle "Отмечайте выполненные клетки" \
		--instructions "Цель: заполнить ряд, колонку или диагональ" \
		--output grid.pdf \
		< tasks.txt

.PHONY: clean
clean:
	rm grid.png
