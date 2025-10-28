from aiogram import Router
from handler.users import (help, start, menu, about_company, filiallar, new, contak, nenu_m,
                           taomlar, taomlar_u, taomlar_f, tomlar_b, kabob, dieta, suv, tort)


def setup_message_router():
    router = Router()
    router.include_router(start.router)
    router.include_router(help.router)
    router.include_router(taomlar.router)
    router.include_router(menu.router)
    router.include_router(about_company.router)
    router.include_router(filiallar.router)
    router.include_router(new.router)
    router.include_router(contak.router)
    router.include_router(nenu_m.router)
    router.include_router(taomlar_u.router)
    router.include_router(taomlar_f.router)
    router.include_router(tomlar_b.router)
    router.include_router(kabob.router)
    router.include_router(dieta.router)
    router.include_router(suv.router)
    router.include_router(tort.router)


    return router