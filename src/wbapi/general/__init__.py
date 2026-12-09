# @generated
# This file was auto-generated. Do not edit by hand.

from __future__ import annotations

from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any

from .methods import (
    CreateInvite,
    DeleteUser,
    GetCommonRating,
    GetCommonSubscriptions,
    GetCommonTariffConstructorOptions,
    GetCommunicationsNews,
    GetCommunicationsNotifications,
    GetPing,
    GetSellerInfo,
    GetUsers,
    UpdateUsersAccess,
)
from .models import (
    CreateInviteAccessItem,
    CreateInviteInvite,
    CreateInviteResponse,
    GetCommunicationsNewsResponse,
    GetCommunicationsNotificationsResponse,
    GetPingResponse,
    GetSellerInfoResponse,
    GetUsersResponse,
    PlanBuilderOptionsInfo,
    SubscriptionsJamInfo,
    SupplierRatingModel,
    UserAccess,
)


if TYPE_CHECKING:
    from ..client import WBApi


class General:
    """Общее.

    В этом разделе:
    - общая информация о WB API
    - как начать работу с WB API
    - как авторизоваться и создавать токены
    - основные статус-коды ответов
    - лимиты запросов
    - как обратиться в поддержку

    С помощью методов этого раздела вы можете:
    - проверить подключение к WB API
    - получить новости и уведомления портала продавцов
    - получить информацию о продавце
    - управлять пользователями продавца
    """

    __slots__ = ("_api",)

    def __init__(self, api: WBApi) -> None:
        self._api = api

    async def create_invite(
        self, *, invite: CreateInviteInvite, access: list[CreateInviteAccessItem] | None = None
    ) -> CreateInviteResponse:
        """Создать приглашение для нового пользователя

        :param access: Настройки доступа к разделам профиля продавца
        """
        return await CreateInvite(invite=invite, access=access).emit(self._api)

    async def delete_user(self, *, deleted_user_id: int) -> None:
        """Удалить пользователя

        :param deleted_user_id: ID пользователя, которому будет закрыт доступ
        """
        await DeleteUser(deleted_user_id=deleted_user_id).emit(self._api)

    async def get_common_rating(self) -> SupplierRatingModel:
        """Получить рейтинг продавца"""
        return await GetCommonRating().emit(self._api)

    async def get_common_subscriptions(self) -> SubscriptionsJamInfo:
        """Получить информацию о подписке Джем"""
        return await GetCommonSubscriptions().emit(self._api)

    async def get_common_tariff_constructor_options(
        self, *, locale: str | None = "ru"
    ) -> PlanBuilderOptionsInfo:
        """Получить информацию об опциях Конструктора тарифов

        :param locale: Язык полей ответа:   - `ru` — русский   - `en` — английский
        """
        return await GetCommonTariffConstructorOptions(locale=locale).emit(self._api)

    async def get_communications_news(
        self, *, from_: str | None = None, from_id: int | None = None
    ) -> GetCommunicationsNewsResponse:
        """Получить новости портала продавцов

        :param from_: Дата, от которой необходимо выдать новости
        :param from_id: ID новости, начиная с которой — включая её — нужно получить список новостей
        """
        return await GetCommunicationsNews(from_=from_, from_id=from_id).emit(self._api)

    async def get_communications_notifications(
        self, *, from_: str | None = None, limit: int | None = 10, timezone: str | None = "Europe/Moscow"
    ) -> GetCommunicationsNotificationsResponse:
        """Получить уведомления портала продавцов

        :param from_: Фильтр по дате и времени: в ответе возвращаются только уведомления, полученные до
            указанной даты и времени. Указывайте значения не позднее текущих. …
        :param limit: Количество уведомлений в ответе
        :param timezone: Временная зона в формате IANA
        """
        return await GetCommunicationsNotifications(from_=from_, limit=limit, timezone=timezone).emit(
            self._api
        )

    async def get_ping(self) -> GetPingResponse:
        """Проверка подключения"""
        return await GetPing().emit(self._api)

    async def get_seller_info(self) -> GetSellerInfoResponse:
        """Получить информацию о продавце"""
        return await GetSellerInfo().emit(self._api)

    async def get_users(
        self,
        *,
        is_invite_only: bool | None = False,
        limit: int | None = 100,
        offset: int | None = 0,
        auto_paginate: bool = False,
    ) -> GetUsersResponse | list[Any]:
        """Получить список активных или приглашённых пользователей продавца

        :param is_invite_only: - `true` — список приглашённых пользователей, которые ещё не активировали
            доступ - `false` или не указан — список активных пользователей профиля
            продавца
        :param limit: Количество активных или приглашённых пользователей в ответе
        :param offset: Сколько элементов пропустить. Например, для значения 10 ответ начнется с 11 элемента
        :param auto_paginate: автоматически собрать все страницы выборки
        """
        call = GetUsers(is_invite_only=is_invite_only, limit=limit, offset=offset)
        return await call.paginate(self._api) if auto_paginate else await call.emit(self._api)

    async def iter_get_users(
        self, *, is_invite_only: bool | None = False, limit: int | None = 100, offset: int | None = 0
    ) -> AsyncIterator[Any]:
        """Получить список активных или приглашённых пользователей продавца — постранично, по одной записи.

        :param is_invite_only: - `true` — список приглашённых пользователей, которые ещё не активировали
            доступ - `false` или не указан — список активных пользователей профиля
            продавца
        :param limit: Количество активных или приглашённых пользователей в ответе
        :param offset: Сколько элементов пропустить. Например, для значения 10 ответ начнется с 11 элемента
        """
        async for item in GetUsers(is_invite_only=is_invite_only, limit=limit, offset=offset).stream(
            self._api
        ):
            yield item

    async def update_users_access(self, *, users_accesses: list[UserAccess]) -> None:
        """Изменить права доступа пользователей

        :param users_accesses: Настройки доступа для пользователя
        """
        await UpdateUsersAccess(users_accesses=users_accesses).emit(self._api)
