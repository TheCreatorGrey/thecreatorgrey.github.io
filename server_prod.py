from workers import WorkerEntrypoint, Response
from site_handler import processRequest

class Default(WorkerEntrypoint):
    async def fetch(self, request):
        return Response(processRequest(request.command, request.path, request.headers))