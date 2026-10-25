import os

mime_types = {
    "html":"text/html",
    "css":"text/css",
    "txt":"text/plain",
    "pdf":"application/pdf",

    "js":"application/javascript",
    "json":"application/json",

    "ttf":"application/x-font-ttf",
    "otf":"application/x-font-opentype",

    "jpeg":"image/jpeg",
    "jpg":"image/jpeg",
    "png":"image/png",
    "webp":"image/webp",
    "gif":"image/gif",
    "svg":"image/svg+xml",

    "mp4":"video/mp4",
    "webm":"video/webm",

    "mp3":"audio/mpeg",
    "wav":"audio/wav",
    "ogg":"audio/ogg"
}

def generateErrorResponse(code, message):
    return {"code":code, "headers":{}, "body":("Error " + str(code) + ": " + message).encode("utf-8")}


def processRequest(command, path, headers):
    response = {"code":200, "headers":{}}
    
    path_split = path.split("?")
    path_only = path_split[0]

    if 1 < len(path_split):
        params = path_split[1]
    else:
        params = {}

    if path_only[-1] == "/":
        path_only += "index.html"

    file_type = path_only.split(".")[-1]

    if file_type in mime_types:
        mime_type =  mime_types[file_type]
    else:
        return generateErrorResponse(415, "Could not find MIME type for an unrecognized file type")

    path_absolute = "public" + path_only
    if os.path.exists(path_absolute):
        with open(path_absolute, "rb") as file: # <--- BE CAREFUL!!!     
            response["headers"]["Content-type"] = mime_type
            response["body"] = file.read()
    else:
        return generateErrorResponse(404, "File not found")

    return response