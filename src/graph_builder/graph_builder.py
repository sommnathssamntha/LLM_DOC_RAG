"""Graph builder for building Langgraph workflow"""

from langgraph.graph import StateGraph, END
from src.states.rag_state import RAGState
from src.nodes.nodes import RAGNodes

class GraphBuilder:
    """Builds and manages the Langgraph workflow"""

    def __init__(self, retriever, llm):
        """Initialize graph builder
        Arg:
            retriever: Document retriever instance
            llm: Language model instance
        """

        self.nodes=RAGNodes(llm, retriever)
        self.graph=None

    def build(self):
        """
        Build the RAG workflow graph

        Returns:
            compile grph instance
        """
        # create state graph
        builder = StateGraph(RAGState)

        #Add notes
        builder.add_node("retriever", self.nodes.retriever_docs)
        builder.add_node("responder", self.nodes.generate_answer)


        #set entry point
        builder.set_entry_point("retriever")

        #add edges
        builder.add_edge("retriever", "responder")
        builder.add_edge("responder", END)

        #compile graph
        self.graph=builder.compile()
        return self.graph
    
    def run(self, question: str):
        """
        Run the RAG workflow with a question

        Args:
            question: User question

        Returns:
            Dictionary with answer and retrieved documents
        """
        if self.graph is None:
            self.build()
        
        result = self.graph.invoke({
            "question": question,
            "retrieved_docs": [],
            "answer": ""
        })
        
        return result