from channels.auth import AuthMiddlewareStack
from channels.db import database_sync_to_async
from knox.models import AuthToken
from knox.settings import CONSTANTS, knox_settings
from django.contrib.auth.models import AnonymousUser




@database_sync_to_async
def get_user(token):
    try:
        token_name, token_key = token.decode("utf-8").split()
        if token_name == knox_settings.AUTH_HEADER_PREFIX:
            auth_token_obj = AuthToken.objects.get(token_key=token_key[:CONSTANTS.TOKEN_KEY_LENGTH])
            user = auth_token_obj.user
       
    except AuthToken.DoesNotExist:
        user = AnonymousUser()

    return user

    

class TokenAuthMiddleware:
    """
    Token authentication middleware for Django Channels 2
    """

    def __init__(self, inner):
        self.inner = inner

    async def __call__(self, scope, receive, send):
        # print("===call===")
        headers = dict(scope["headers"])
        query_parameters = {}
        list_of_lists = [param.split(b"=") for param in scope["query_string"].split(b"&")]
        filtered = [sublist for sublist in list_of_lists if len(sublist) == 2]
        if len(filtered) > 0:
            query_parameters = dict(filtered)
        # print(query_parameters)

        if b"authorization" in headers:
            token = headers[b"authorization"]
            scope["user"] = await get_user(token)

        elif b"token_key" in query_parameters:
            token = bytes(knox_settings.AUTH_HEADER_PREFIX, "utf-8") + b" " + query_parameters[b"token_key"]
            scope["user"] = await get_user(token)

        # if "user" in scope:
        #     if scope["user"].is_authenticated:
        #         # User is authenticated
        #         print("User is authenticated")
        #     else:
        #         # User is not authenticated or not provided
        #         print("User is not authenticated")

        return await self.inner(scope, receive, send)
        


TokenAuthMiddlewareStack = lambda inner: TokenAuthMiddleware(AuthMiddlewareStack(inner))