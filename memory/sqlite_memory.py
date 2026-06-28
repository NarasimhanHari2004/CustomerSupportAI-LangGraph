from langgraph.checkpoint.sqlite import SqliteSaver

DATABASE = "database/memory.db"

memory_context = SqliteSaver.from_conn_string(DATABASE)