.PHONY: install
install: 
	pip install -r requirements.txt
	cd ./playground-agents && pnpm install && cd -
	cd ./data-agent-ui && pnpm install && cd -

.PHONY: server
server: 
	PYTHONPATH=src python -m uvicorn main:app --port 7777

.PHONY: load_data
load_data:
	python src/data_process.py

.PHONY: playground
playground: 
	cd ./playground-agents && pnpm dev && cd -

.PHONY: data_agent
data_agent: 
	cd ./data-agent-ui && pnpm dev && cd -