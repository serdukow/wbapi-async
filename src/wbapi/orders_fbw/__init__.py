# @generated
# This file was auto-generated. Do not edit by hand.

from __future__ import annotations

from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any

from .methods import (
    CreateAcceptanceOption,
    CreateSuppliesDraft,
    CreateSuppliesDraftsItem,
    DeleteSuppliesDraft,
    DeleteSuppliesDraftsItem,
    GetSupplies,
    GetSuppliesById,
    GetSuppliesDiscrepancies,
    GetSuppliesDrafts,
    GetSuppliesDraftsItems,
    GetSuppliesGoods,
    GetSuppliesPackage,
    GetTransitTariffs,
    GetWarehouses,
)
from .models import (
    ModelsBox,
    ModelsDateFilterRequest,
    ModelsDraftAddItemsErrorResponse,
    ModelsDraftCreateResponse,
    ModelsDraftDeleteItemsErrorResponse,
    ModelsGoodInSupply,
    ModelsItem,
    ModelsItemDiscrepancyResponse,
    ModelsListDraftItemsResponse,
    ModelsListDraftsResponse,
    ModelsOptionsResultModel,
    ModelsSupply,
    ModelsSupplyDetails,
    ModelsTransitTariff,
    ModelsWarehousesResultItems,
)


if TYPE_CHECKING:
    from ..client import WBApi


class OrdersFbw:
    """Поставки FBW.

    Узнать больше о поставках FBW можно в справочном центре

    С помощью методов этого раздела вы можете:
      - получить информацию для формирования поставок
      - получить информацию о поставках
      - управлять черновиками поставок
    """

    __slots__ = ("_api",)

    def __init__(self, api: WBApi) -> None:
        self._api = api

    async def create_acceptance_option(
        self, *, body: Any, warehouse_id: int | None = None
    ) -> ModelsOptionsResultModel:
        """Опции приёмки

        :param warehouse_id: ID склада.  Если параметр не указан, возвращаются данные по всем складам.
            **Максимум одно значение**
        """
        return await CreateAcceptanceOption(body=body, warehouse_id=warehouse_id).emit(self._api)

    async def create_supplies_draft(self) -> ModelsDraftCreateResponse:
        """Создать черновик"""
        return await CreateSuppliesDraft().emit(self._api)

    async def create_supplies_drafts_item(
        self, *, draft_id: str | int, items: list[ModelsItem]
    ) -> ModelsDraftAddItemsErrorResponse:
        """Добавить товары в черновик

        :param draft_id: ID черновика
        :param items: Список товаров
        """
        return await CreateSuppliesDraftsItem(draft_id=draft_id, items=items).emit(self._api)

    async def delete_supplies_draft(self, *, draft_id: str | int) -> None:
        """Удалить черновик

        :param draft_id: ID черновика
        """
        await DeleteSuppliesDraft(draft_id=draft_id).emit(self._api)

    async def delete_supplies_drafts_item(
        self, *, draft_id: str | int, skus: list[str]
    ) -> ModelsDraftDeleteItemsErrorResponse:
        """Удалить товары из черновика

        :param draft_id: ID черновика
        :param skus: Список баркодов
        """
        return await DeleteSuppliesDraftsItem(draft_id=draft_id, skus=skus).emit(self._api)

    async def get_supplies(
        self,
        *,
        dates: list[ModelsDateFilterRequest] | None = None,
        limit: int | None = 1000,
        offset: int | None = 0,
        status_ids: list[int] | None = None,
        auto_paginate: bool = False,
    ) -> list[ModelsSupply] | list[Any]:
        """Список поставок

        :param dates: Фильтр по датам
        :param limit: Количество записей в ответе
        :param offset: После какого элемента выдавать данные
        :param status_ids: Фильтр поставок по статусам. Возможные значения:   - `1` — Не запланировано   -
            `2` — Запланировано   - `3` — Отгрузка разрешена   - `4` — Идёт приёмка …
        :param auto_paginate: автоматически собрать все страницы выборки
        """
        call = GetSupplies(dates=dates, limit=limit, offset=offset, status_ids=status_ids)
        return await call.paginate(self._api) if auto_paginate else await call.emit(self._api)

    async def iter_get_supplies(
        self,
        *,
        dates: list[ModelsDateFilterRequest] | None = None,
        limit: int | None = 1000,
        offset: int | None = 0,
        status_ids: list[int] | None = None,
    ) -> AsyncIterator[Any]:
        """Список поставок — постранично, по одной записи.

        :param dates: Фильтр по датам
        :param limit: Количество записей в ответе
        :param offset: После какого элемента выдавать данные
        :param status_ids: Фильтр поставок по статусам. Возможные значения:   - `1` — Не запланировано   -
            `2` — Запланировано   - `3` — Отгрузка разрешена   - `4` — Идёт приёмка …
        """
        async for item in GetSupplies(dates=dates, limit=limit, offset=offset, status_ids=status_ids).stream(
            self._api
        ):
            yield item

    async def get_supplies_by_id(
        self, *, id_: str | int, is_preorder_id: bool | None = False
    ) -> ModelsSupplyDetails:
        """Детали поставки

        :param id_: ID поставки или заказа
        :param is_preorder_id: Поиск по:   - `true` — ID заказа, если в `ID` передаёте ID заказа   - `false`
            — ID поставки, если в `ID` передаёте ID поставки
        """
        return await GetSuppliesById(id_=id_, is_preorder_id=is_preorder_id).emit(self._api)

    async def get_supplies_discrepancies(
        self, *, supply_id: str | int
    ) -> list[ModelsItemDiscrepancyResponse]:
        """Расхождения в поставке

        :param supply_id: ID поставки
        """
        return await GetSuppliesDiscrepancies(supply_id=supply_id).emit(self._api)

    async def get_supplies_drafts(
        self,
        *,
        limit: int | None = 1000,
        offset: int | None = 0,
        order: str | None = "desc",
        sort: str | None = "createDt",
        auto_paginate: bool = False,
    ) -> ModelsListDraftsResponse | list[Any]:
        """Список черновиков

        :param limit: Количество черновиков в ответе
        :param offset: Сколько элементов пропустить. Например, для значения 10 ответ начнется с 11 элемента
        :param order: Порядок выдачи:   - `desc` — по убыванию   - `asc` — по возрастанию
        :param sort: Сортировка:   - `createdDt` — по дате создания черновика   - `updatedDt` — по дате
            обновления черновика
        :param auto_paginate: автоматически собрать все страницы выборки
        """
        call = GetSuppliesDrafts(limit=limit, offset=offset, order=order, sort=sort)
        return await call.paginate(self._api) if auto_paginate else await call.emit(self._api)

    async def iter_get_supplies_drafts(
        self,
        *,
        limit: int | None = 1000,
        offset: int | None = 0,
        order: str | None = "desc",
        sort: str | None = "createDt",
    ) -> AsyncIterator[Any]:
        """Список черновиков — постранично, по одной записи.

        :param limit: Количество черновиков в ответе
        :param offset: Сколько элементов пропустить. Например, для значения 10 ответ начнется с 11 элемента
        :param order: Порядок выдачи:   - `desc` — по убыванию   - `asc` — по возрастанию
        :param sort: Сортировка:   - `createdDt` — по дате создания черновика   - `updatedDt` — по дате
            обновления черновика
        """
        async for item in GetSuppliesDrafts(limit=limit, offset=offset, order=order, sort=sort).stream(
            self._api
        ):
            yield item

    async def get_supplies_drafts_items(self, *, draft_id: str | int) -> ModelsListDraftItemsResponse:
        """Список товаров в черновике

        :param draft_id: ID черновика
        """
        return await GetSuppliesDraftsItems(draft_id=draft_id).emit(self._api)

    async def get_supplies_goods(
        self,
        *,
        id_: str | int,
        is_preorder_id: bool | None = False,
        limit: int | None = 100,
        offset: int | None = 0,
        auto_paginate: bool = False,
    ) -> list[ModelsGoodInSupply] | list[Any]:
        """Товары поставки

        :param id_: ID поставки или заказа
        :param is_preorder_id: Поиск по:   - `true` — ID заказа, если в `ID` передаёте ID заказа   - `false`
            — ID поставки, если в `ID` передаёте ID поставки
        :param limit: Количество записей в ответе
        :param offset: После какого элемента выдавать данные
        :param auto_paginate: автоматически собрать все страницы выборки
        """
        call = GetSuppliesGoods(id_=id_, is_preorder_id=is_preorder_id, limit=limit, offset=offset)
        return await call.paginate(self._api) if auto_paginate else await call.emit(self._api)

    async def iter_get_supplies_goods(
        self,
        *,
        id_: str | int,
        is_preorder_id: bool | None = False,
        limit: int | None = 100,
        offset: int | None = 0,
    ) -> AsyncIterator[Any]:
        """Товары поставки — постранично, по одной записи.

        :param id_: ID поставки или заказа
        :param is_preorder_id: Поиск по:   - `true` — ID заказа, если в `ID` передаёте ID заказа   - `false`
            — ID поставки, если в `ID` передаёте ID поставки
        :param limit: Количество записей в ответе
        :param offset: После какого элемента выдавать данные
        """
        async for item in GetSuppliesGoods(
            id_=id_, is_preorder_id=is_preorder_id, limit=limit, offset=offset
        ).stream(self._api):
            yield item

    async def get_supplies_package(self, *, id_: str | int) -> list[ModelsBox]:
        """Упаковка поставки

        :param id_: ID поставки
        """
        return await GetSuppliesPackage(id_=id_).emit(self._api)

    async def get_transit_tariffs(self) -> list[ModelsTransitTariff]:
        """Транзитные направления"""
        return await GetTransitTariffs().emit(self._api)

    async def get_warehouses(self) -> list[ModelsWarehousesResultItems]:
        """Список складов"""
        return await GetWarehouses().emit(self._api)
