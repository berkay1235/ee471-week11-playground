from django.http import JsonResponse
from django.views import View


class HelloView(View):
    """Return a greeting message.

    GET /api/hello/?name=<name>
    """

    def get(self, request, *args, **kwargs):
        name = request.GET.get("name")
        if not name or not name.strip():
            return JsonResponse(
                {"error": "name query parameter is required"}, status=400
            )
        return JsonResponse({"message": f"Hello, {name.strip()}!"})
