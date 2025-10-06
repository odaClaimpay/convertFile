from fastapi import FastAPI, UploadFile, File
from fastapi.responses import FileResponse, RedirectResponse
from docx import Document
import tempfile, os, uvicorn

app = FastAPI()

@app.get("/")
def root():
    return RedirectResponse(url="/docs")

@app.post("/clean-docx/")
async def clean_docx(file: UploadFile = File(...)):
    # Guardar archivo temporalmente
    temp_input = tempfile.NamedTemporaryFile(delete=False, suffix=".docx")
    temp_input.write(await file.read())
    temp_input.close()
    
    # Abrir y limpiar contenido
    doc = Document(temp_input.name)
    for para in doc.paragraphs:
        para.text = para.text.replace("$", "")
    
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                for para in cell.paragraphs:
                    para.text = para.text.replace("$", "")
    
    # Guardar nuevo archivo
    temp_output = tempfile.NamedTemporaryFile(delete=False, suffix=".docx")
    doc.save(temp_output.name)
    
    # Responder con archivo limpio
    return FileResponse(temp_output.name, filename=file.filename)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))  # Azure asigna el puerto en la variable de entorno
    uvicorn.run("convertFile:app", host="0.0.0.0", port=port, reload=False)