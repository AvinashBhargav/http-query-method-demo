from django.http import HttpResponseNotAllowed, JsonResponse


def query_view(request):
    if request.method != "QUERY":
        return HttpResponseNotAllowed(["QUERY"])
    return JsonResponse(
        {
            "method": request.method,
            "body": request.body.decode("utf-8", errors="replace"),
        }
    )


def health_view(request):
    return JsonResponse({"ok": True})
