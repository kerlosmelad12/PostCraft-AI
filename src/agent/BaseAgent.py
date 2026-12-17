from abc import ABC, abstractmethod
from typing import Any, Callable
from langgraph.graph import END, START, StateGraph


class GraphAgent(ABC):
    def __init__(self,state_schema: type[Any],  memory: Any = None, tools: list[Any] | None = None,) -> None:
        self.state_schema = state_schema
        self.builder: StateGraph = StateGraph(state_schema)
        self.start = START
        self.end = END
        self.memory = memory
        self.tools = tools or []
        self._compiled: Any = None

    def add_node(self, name: str, action: Callable[..., Any])-> "GraphAgent":
        self.builder.add_node(name, action)
        return self

    def add_edge(self, source: Any, target: Any)-> "GraphAgent":
        self.builder.add_edge(source, target)
        return self

    def add_conditional_edge(self, source: Any, path_fn: Callable[..., Any], path_map: dict[Any, Any] ) -> "GraphAgent":
        self.builder.add_conditional_edges(source, path_fn, path_map)
        return self

    def compile(self) :
        self._compiled = self.builder.compile(checkpointer=self.memory)
        return self._compiled

    @abstractmethod
    def build(self) -> Any:
        pass


    def invoke( self, state: dict[str, Any] , config: dict[str, Any] ):
        if self._compiled is None:
            self.compile()
        return self._compiled.invoke(state, config=config)
