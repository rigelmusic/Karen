//! MemoryBackend trait for all storage backends.

use karen_core::{KarenError, RetrievalResult};
use serde_json::Value;

pub trait MemoryBackend: Send + Sync {
    fn backend_id(&self) -> &str;
    fn store(
        &self,
        content: &str,
        source: &str,
        metadata: Option<&Value>,
    ) -> Result<String, KarenError>;
    fn retrieve(
        &self,
        query: &str,
        top_k: usize,
    ) -> Result<Vec<RetrievalResult>, KarenError>;
    fn delete(&self, doc_id: &str) -> Result<bool, KarenError>;
    fn clear(&self) -> Result<(), KarenError>;
    fn count(&self) -> Result<usize, KarenError>;
}
