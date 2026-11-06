.PHONY: test backend frontend mcp

test:
	cd backend && python -m unittest -v test_scanner

backend:
	cd backend && uvicorn main:app --reload --port 8000

frontend:
	cd frontend && npm run dev

mcp:
	python backend/mcp_server.py
