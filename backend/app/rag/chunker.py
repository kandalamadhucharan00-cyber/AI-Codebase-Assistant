import time
import uuid
from typing import List, Dict, Any

class CodeChunker:
    """
    Intelligent codebase source file chunker. Splits code text on line boundaries,
    preferring functions, classes, interfaces, markdown headers, and bracket boundaries,
    falling back to line-based character limit splits with overlap.
    """
    def __init__(self, chunk_size: int = 1000, chunk_overlap: int = 200):
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap

    def chunk_file(self, file_meta: Dict[str, Any]) -> List[Dict[str, Any]]:
        """
        Splits a single file's content into logical chunks.
        Returns a list of chunks, each containing the chunk text and standard metadata.
        """
        content = file_meta.get("content", "")
        project_id = file_meta.get("project_id", "")
        file_name = file_meta.get("file_name", "")
        relative_path = file_meta.get("relative_path", "")
        language = file_meta.get("language", "Unknown")
        
        if not content.strip():
            return []
            
        chunks = []
        lines = content.splitlines()
        total_lines = len(lines)
        created_time = time.time()
        
        current_chunk_lines: List[str] = []
        current_chunk_chars = 0
        start_line = 1
        
        i = 0
        while i < len(lines):
            line = lines[i]
            line_len = len(line) + 1 # Include newline char length
            
            # Boundary markers detection:
            # We look for definition keywords to split cleanly when the chunk reaches a minimal size.
            is_boundary = False
            if current_chunk_chars > 400:
                stripped = line.strip()
                if language == "Python" and (stripped.startswith("def ") or stripped.startswith("class ")):
                    is_boundary = True
                elif language in ("JavaScript", "TypeScript") and (
                    stripped.startswith("function ") or 
                    stripped.startswith("class ") or 
                    stripped.startswith("const ") and "=>" in stripped or
                    stripped.startswith("export class ") or
                    stripped.startswith("export function ")
                ):
                    is_boundary = True
                elif language == "Markdown" and stripped.startswith("#"):
                    is_boundary = True
                elif language in ("Java", "C++", "C", "C#", "Go", "Rust") and (
                    stripped.startswith("class ") or 
                    stripped.startswith("struct ") or 
                    stripped.startswith("fn ") or 
                    stripped.startswith("public ") or 
                    stripped.startswith("private ") or 
                    stripped.startswith("void ")
                ):
                    is_boundary = True
                elif language in ("JSON", "YAML") and (stripped.startswith("-") or (stripped.startswith('"') and stripped.endswith("{"))):
                    is_boundary = True
            
            if is_boundary or (current_chunk_chars + line_len > self.chunk_size):
                if current_chunk_lines:
                    chunk_text = "\n".join(current_chunk_lines)
                    end_line = start_line + len(current_chunk_lines) - 1
                    chunk_id = str(uuid.uuid4())
                    
                    chunks.append({
                        "project_id": project_id,
                        "chunk_id": chunk_id,
                        "file_name": file_name,
                        "relative_path": relative_path,
                        "language": language,
                        "start_line": start_line,
                        "end_line": end_line,
                        "total_lines": total_lines,
                        "created_time": created_time,
                        "chunk_text": chunk_text
                    })
                    
                    # Backtrack to satisfy overlap requirements
                    overlap_chars = 0
                    overlap_lines_count = 0
                    for rev_line in reversed(current_chunk_lines):
                        rev_len = len(rev_line) + 1
                        if overlap_chars + rev_len > self.chunk_overlap:
                            break
                        overlap_chars += rev_len
                        overlap_lines_count += 1
                        
                    if overlap_lines_count > 0:
                        current_chunk_lines = current_chunk_lines[-overlap_lines_count:]
                        current_chunk_chars = overlap_chars
                        start_line = end_line - overlap_lines_count + 2
                    else:
                        current_chunk_lines = []
                        current_chunk_chars = 0
                        start_line = end_line + 2
                        
            current_chunk_lines.append(line)
            current_chunk_chars += line_len
            i += 1
            
        # Add the remaining lines
        if current_chunk_lines:
            chunk_text = "\n".join(current_chunk_lines)
            end_line = start_line + len(current_chunk_lines) - 1
            chunk_id = str(uuid.uuid4())
            chunks.append({
                "project_id": project_id,
                "chunk_id": chunk_id,
                "file_name": file_name,
                "relative_path": relative_path,
                "language": language,
                "start_line": start_line,
                "end_line": end_line,
                "total_lines": total_lines,
                "created_time": created_time,
                "chunk_text": chunk_text
            })
            
        return chunks
