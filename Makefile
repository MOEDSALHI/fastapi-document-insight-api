run:
	uvicorn app.main:app --reload

test:
	pytest -v

docker-build:
	docker build -t fastapi-document-insight-api .

docker-run:
	docker run --rm -p 8000:8000 --env-file .env fastapi-document-insight-api