"""Langgraph nodes for RAG workflow"""

from src.states.rag_state import RAGState



class RAGNodes:
    """Contains node functions for RAG workflow"""

    def __init__(self, llm, retriever):
        """
        initialize RAG nodes

        Args:
         llm: Langugae model instance
         retriever: Document retriever instance
           
        
        """
        self.retriever=retriever
        self.llm=llm

    def retriever_docs(self, state: RAGState) -> RAGState:
        """
        Retrieve relevant document node

        Args:
            state: Current RAG state
        
        Returns:
            Updated RAG state with retrieved documents
        """
        docs=self.retriever.invoke(state.question)
        return RAGState(
            question=state.question,
            retrieved_docs=docs

        )
    
    def generate_answer(self, state:RAGState) -> RAGState:
        """
        Generate answer from retrieved documents node

        Args:
            state: current rag state with retrieved documents

        Return:
            updated Rag state with generated answer
        """

        #combine retrieved documents into context
        context = "\n\n".join([doc.page_content for doc in state.retrieved_docs])

        #create prompt
        prompt =f"""
                Context: {context}
                Question: {state.question}
        """
        # Generate response 
        response = self.llm.invoke(prompt)

        return RAGState(
            question=state.question,
            retrieved_docs= state.retrieved_docs,
            answer= response.content
        )