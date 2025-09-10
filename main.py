import io
from fastapi import FastAPI, Request, UploadFile, Response, HTTPException
from fastapi.staticfiles import StaticFiles
from markitdown import MarkItDown


app = FastAPI()


@app.post("/uploadfile/")
async def convert_file(file: UploadFile):
    try:
        contents = await file.read()
        converter = MarkItDown()
        result = converter.convert(io.BytesIO(contents))
        return Response(content=result.text_content)
    except Exception as e:
        print(f"Error during conversion: {str(e)}")
        raise HTTPException(status_code=500, detail=f"转换失败: {str(e)}")


@app.post("/convertPage/")
async def convert_page(url: str):
    try:
        converter = MarkItDown()
        result = converter.convert(url)
        return Response(content=result.text_content)
    except Exception as e:
        print(f"Error during conversion: {str(e)}")
        raise HTTPException(status_code=500, detail=f"转换失败: {str(e)}")


app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/")
async def read_root(request: Request):
    return Response(
        content=open("static/index.html", "r", encoding="utf-8").read(),
        media_type="text/html"
    )
