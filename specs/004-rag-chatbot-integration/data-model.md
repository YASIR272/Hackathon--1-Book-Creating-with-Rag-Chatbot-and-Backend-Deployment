# Data Model for RAG Chatbot Integration

## Entities

### ChatQuery
**Description**: Represents a user's question or input that triggers the RAG process
- **Fields**:
  - `query_text` (string): The actual question text from the user
  - `selected_text` (string, optional): Text selected by the user on the page (null for general queries)
  - `context_mode` (enum: "general", "selected_text"): Indicates whether this is a general book query or a selected text query
  - `session_id` (string, optional): Identifier for the conversation session
  - `timestamp` (datetime): When the query was submitted
- **Validation**:
  - `query_text` must not be empty
  - If `context_mode` is "selected_text", then `selected_text` must not be empty
- **Relationships**: None

### RetrievedContext
**Description**: Book content segments retrieved from the vector database that are relevant to the user's query
- **Fields**:
  - `content` (string): The text content retrieved from the book
  - `source_document` (string): Reference to the source document/page in the book
  - `section_title` (string, optional): Title of the section where the content was found
  - `similarity_score` (float): How relevant this content is to the query (0.0 to 1.0)
  - `chunk_id` (string): Unique identifier for this content chunk
- **Validation**:
  - `content` must not be empty
  - `similarity_score` must be between 0.0 and 1.0
- **Relationships**: Linked to ChatQuery during the RAG process

### GeneratedResponse
**Description**: AI-generated answer based on the user's query and retrieved context
- **Fields**:
  - `response_text` (string): The AI-generated answer
  - `sources` (array of strings): List of source documents/pages referenced in the response
  - `confidence_score` (float): Confidence level of the response (0.0 to 1.0)
  - `timestamp` (datetime): When the response was generated
  - `query_id` (string): Reference to the original ChatQuery
- **Validation**:
  - `response_text` must not be empty
  - `confidence_score` must be between 0.0 and 1.0
- **Relationships**: References ChatQuery that triggered this response

### DocumentEmbedding
**Description**: Vector representation of book content sections used for similarity search in the RAG process
- **Fields**:
  - `document_id` (string): Unique identifier for the document
  - `content` (string): The text content that was embedded
  - `embedding_vector` (array of floats): The vector representation of the content
  - `source_path` (string): Path to the source document in the book
  - `section_title` (string): Title of the section
  - `metadata` (object): Additional metadata about the document chunk
- **Validation**:
  - `embedding_vector` must have a fixed dimension based on the embedding model
  - `content` must not be empty
- **Relationships**: Used during retrieval to find relevant content for queries