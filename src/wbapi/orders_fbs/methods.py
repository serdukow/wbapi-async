# @generated
# This file was auto-generated. Do not edit by hand.

from __future__ import annotations

from ..client.method import WBMethod
from ..utils.token import Scope
from .models import (
    CreatePassesResponse,
    CreateSuppliesTrbxResponse,
    CreateSupplyResponse,
    CrossborderTurkeyClientInfoResp,
    GetOrdersNewResponse,
    GetOrdersResponse,
    GetOrdersStatusResponse,
    GetOrdersStickersResponse,
    GetSettingsAutoreturnsItemsResponse,
    GetSettingsAutoreturnsResponse,
    GetSettingsAutoreturnsSubcategoriesRestrictedResponse,
    GetStatusHistoryResponse,
    GetStickersCrossBorderResponse,
    GetSuppliesBarcodeResponse,
    GetSuppliesOrdersReshipmentResponse,
    GetSuppliesResponse,
    GetSuppliesTrbxResponse,
    GetSuppliesTrbxStickersResponse,
    GetSuppliesWaybillStatusResponse,
    Pass,
    PassOffice,
    ShippingPointsResponse,
    Supply,
    SupplyDispatchPointsResponse,
    UpdateSettingsAutoreturnsItemResponse,
    UpdateSuppliesDispatchMethodResponse,
    UpdateSuppliesWaybillResponse,
    UpdateSupplyShippingMethod,
    UpdateSupplyWaybill,
    V3ArchiveOrders,
    V3OrdersMetaAPI,
    V3SupplyOrderIDsAPI,
    V3TransferOrdersToAssemblyResponse,
)


class CancelOrder(WBMethod[None]):
    """Отменить сборочное задание

    PATCH /api/v3/orders/{orderId}/cancel
    """

    __path__ = "/api/v3/orders/{orderId}/cancel"
    __http_method__ = "PATCH"
    __returns__ = None
    __path_params__ = ("orderId",)
    __scope__ = Scope.MARKETPLACE
    __host__ = "https://marketplace-api.wildberries.ru"
    __sandbox_host__ = "https://marketplace-api-sandbox.wildberries.ru"
    __rate_limits__ = {"all": (12000, 20)}

    order_id: str | int
    """ID сборочного задания"""


class CreatePasses(WBMethod[CreatePassesResponse]):
    """Создать пропуск

    POST /api/v3/passes
    """

    __path__ = "/api/v3/passes"
    __http_method__ = "POST"
    __returns__ = CreatePassesResponse
    __scope__ = Scope.MARKETPLACE
    __host__ = "https://marketplace-api.wildberries.ru"
    __sandbox_host__ = "https://marketplace-api-sandbox.wildberries.ru"
    __body_fields__ = {
        "first_name": "firstName",
        "last_name": "lastName",
        "car_model": "carModel",
        "car_number": "carNumber",
        "office_id": "officeId",
    }
    __body_required__ = True

    car_model: str
    """Марка машины"""
    car_number: str
    """Номер машины"""
    first_name: str
    """Имя водителя"""
    last_name: str
    """Фамилия водителя"""
    office_id: int
    """ID склада"""


class CreateSuppliesTrbx(WBMethod[CreateSuppliesTrbxResponse]):
    """Добавить грузоместа к поставке

    POST /api/v3/supplies/{supplyId}/trbx
    """

    __path__ = "/api/v3/supplies/{supplyId}/trbx"
    __http_method__ = "POST"
    __returns__ = CreateSuppliesTrbxResponse
    __path_params__ = ("supplyId",)
    __scope__ = Scope.MARKETPLACE
    __host__ = "https://marketplace-api.wildberries.ru"
    __sandbox_host__ = "https://marketplace-api-sandbox.wildberries.ru"
    __rate_limits__ = {"all": (4000, 20)}
    __body_fields__ = {"amount": "amount"}

    amount: int
    """Количество грузомест, которые необходимо добавить к поставке"""
    supply_id: str | int
    """ID поставки"""


class CreateSupply(WBMethod[CreateSupplyResponse]):
    """Создать новую поставку

    POST /api/v3/supplies
    """

    __path__ = "/api/v3/supplies"
    __http_method__ = "POST"
    __returns__ = CreateSupplyResponse
    __scope__ = Scope.MARKETPLACE
    __host__ = "https://marketplace-api.wildberries.ru"
    __sandbox_host__ = "https://marketplace-api-sandbox.wildberries.ru"
    __rate_limits__ = {"all": (4000, 20)}
    __body_fields__ = {"name": "name"}
    __body_required__ = True

    name: str | None = None
    """Наименование поставки"""


class DeleteOrdersMeta(WBMethod[None]):
    """Удалить идентификаторы маркировки сборочного задания

    DELETE /api/v3/orders/{orderId}/meta
    """

    __path__ = "/api/v3/orders/{orderId}/meta"
    __http_method__ = "DELETE"
    __returns__ = None
    __path_params__ = ("orderId",)
    __query_params__ = {"key": "key"}
    __scope__ = Scope.MARKETPLACE
    __host__ = "https://marketplace-api.wildberries.ru"
    __sandbox_host__ = "https://marketplace-api-sandbox.wildberries.ru"
    __rate_limits__ = {"all": (4000, 20)}

    key: str
    """Название идентификаторов маркировки для удаления. Передаётся только одно значение."""
    order_id: str | int
    """ID сборочного задания"""


class DeletePasses(WBMethod[None]):
    """Удалить пропуск

    DELETE /api/v3/passes/{passId}
    """

    __path__ = "/api/v3/passes/{passId}"
    __http_method__ = "DELETE"
    __returns__ = None
    __path_params__ = ("passId",)
    __scope__ = Scope.MARKETPLACE
    __host__ = "https://marketplace-api.wildberries.ru"
    __sandbox_host__ = "https://marketplace-api-sandbox.wildberries.ru"
    __rate_limits__ = {"all": (4000, 20)}

    pass_id: str | int
    """ID пропуска"""


class DeleteSuppliesTrbx(WBMethod[None]):
    """Удалить грузоместа из поставки

    DELETE /api/v3/supplies/{supplyId}/trbx
    """

    __path__ = "/api/v3/supplies/{supplyId}/trbx"
    __http_method__ = "DELETE"
    __returns__ = None
    __path_params__ = ("supplyId",)
    __scope__ = Scope.MARKETPLACE
    __host__ = "https://marketplace-api.wildberries.ru"
    __sandbox_host__ = "https://marketplace-api-sandbox.wildberries.ru"
    __rate_limits__ = {"all": (4000, 20)}
    __body_fields__ = {"trbx_ids": "trbxIds"}

    supply_id: str | int
    """ID поставки"""
    trbx_ids: list[str]
    """Список ID грузомест, которые необходимо удалить"""


class DeleteSupply(WBMethod[None]):
    """Удалить поставку

    DELETE /api/v3/supplies/{supplyId}
    """

    __path__ = "/api/v3/supplies/{supplyId}"
    __http_method__ = "DELETE"
    __returns__ = None
    __path_params__ = ("supplyId",)
    __scope__ = Scope.MARKETPLACE
    __host__ = "https://marketplace-api.wildberries.ru"
    __sandbox_host__ = "https://marketplace-api-sandbox.wildberries.ru"
    __rate_limits__ = {"all": (4000, 20)}

    supply_id: str | int
    """ID поставки"""


class GetOrders(WBMethod[GetOrdersResponse]):
    """Получить информацию о сборочных заданиях

    GET /api/v3/orders
    """

    __path__ = "/api/v3/orders"
    __http_method__ = "GET"
    __returns__ = GetOrdersResponse
    __query_params__ = {"limit": "limit", "next_": "next", "date_from": "dateFrom", "date_to": "dateTo"}
    __scope__ = Scope.MARKETPLACE
    __host__ = "https://marketplace-api.wildberries.ru"
    __sandbox_host__ = "https://marketplace-api-sandbox.wildberries.ru"
    __rate_limits__ = {"all": (4000, 20)}
    __paginate__ = "next"
    __items__ = "orders"

    limit: int
    """Параметр пагинации. Устанавливает предельное количество возвращаемых данных."""
    next_: int
    """Параметр пагинации. Устанавливает значение, с которого надо получить следующий пакет данных.
    Для получения полного списка данных должен быть равен `0` в первом …
    """
    date_from: int | None = None
    """Дата начала периода в формате Unix timestamp. По умолчанию — дата за 30 дней до запроса.
    Часовой пояс — UTC
    """
    date_to: int | None = None
    """Дата конца периода в формате Unix timestamp. Часовой пояс — UTC"""


class GetOrdersArchive(WBMethod[V3ArchiveOrders]):
    """Получить список архивных сборочных заданий

    GET /api/marketplace/v3/fbs/orders/archive
    """

    __path__ = "/api/marketplace/v3/fbs/orders/archive"
    __http_method__ = "GET"
    __returns__ = V3ArchiveOrders
    __query_params__ = {"year": "year", "month": "month", "next_": "next", "limit": "limit"}
    __scope__ = Scope.MARKETPLACE
    __host__ = "https://marketplace-api.wildberries.ru"
    __rate_limits__ = {"all": (4000, 20)}
    __paginate__ = "next"
    __items__ = "orders"

    limit: int
    """Количество сборочных заданий в ответе"""
    month: int
    """Месяц создания заказа"""
    next_: int
    """Параметр пагинации. Устанавливает значение, с которого надо получить следующий пакет данных.
    Для получения полного списка данных должен быть равен `0` в первом …
    """
    year: int
    """Год создания заказа"""


class GetOrdersClient(WBMethod[CrossborderTurkeyClientInfoResp]):
    """Заказы с информацией по клиенту

    POST /api/v3/orders/client
    """

    __path__ = "/api/v3/orders/client"
    __http_method__ = "POST"
    __returns__ = CrossborderTurkeyClientInfoResp
    __scope__ = Scope.MARKETPLACE
    __host__ = "https://marketplace-api.wildberries.ru"
    __sandbox_host__ = "https://marketplace-api-sandbox.wildberries.ru"
    __rate_limits__ = {"all": (4000, 20)}
    __items__ = "orders"
    __body_fields__ = {"orders": "orders"}
    __body_required__ = True

    orders: list[int] | None = None
    """Список заказов"""


class GetOrdersMeta(WBMethod[V3OrdersMetaAPI]):
    """Получить идентификаторы маркировки сборочных заданий

    POST /api/marketplace/v3/orders/meta
    """

    __path__ = "/api/marketplace/v3/orders/meta"
    __http_method__ = "POST"
    __returns__ = V3OrdersMetaAPI
    __scope__ = Scope.MARKETPLACE
    __host__ = "https://marketplace-api.wildberries.ru"
    __sandbox_host__ = "https://marketplace-api-sandbox.wildberries.ru"
    __rate_limits__ = {"all": (4000, 20)}
    __items__ = "orders"
    __body_fields__ = {"orders": "orders"}
    __body_required__ = True

    orders: list[int]
    """Не более 100 элементов"""


class GetOrdersNew(WBMethod[GetOrdersNewResponse]):
    """Получить список новых сборочных заданий

    GET /api/v3/orders/new
    """

    __path__ = "/api/v3/orders/new"
    __http_method__ = "GET"
    __returns__ = GetOrdersNewResponse
    __scope__ = Scope.MARKETPLACE
    __host__ = "https://marketplace-api.wildberries.ru"
    __sandbox_host__ = "https://marketplace-api-sandbox.wildberries.ru"
    __rate_limits__ = {"all": (4000, 20)}
    __items__ = "orders"


class GetOrdersStatus(WBMethod[GetOrdersStatusResponse]):
    """Получить статусы сборочных заданий

    POST /api/v3/orders/status
    """

    __path__ = "/api/v3/orders/status"
    __http_method__ = "POST"
    __returns__ = GetOrdersStatusResponse
    __scope__ = Scope.MARKETPLACE
    __host__ = "https://marketplace-api.wildberries.ru"
    __sandbox_host__ = "https://marketplace-api-sandbox.wildberries.ru"
    __rate_limits__ = {"all": (4000, 20)}
    __items__ = "orders"
    __body_fields__ = {"orders": "orders"}

    orders: list[int]
    """Список ID сборочных заданий"""


class GetOrdersStickers(WBMethod[GetOrdersStickersResponse]):
    """Получить стикеры сборочных заданий

    POST /api/v3/orders/stickers
    """

    __path__ = "/api/v3/orders/stickers"
    __http_method__ = "POST"
    __returns__ = GetOrdersStickersResponse
    __query_params__ = {"type_": "type", "width": "width", "height": "height"}
    __scope__ = Scope.MARKETPLACE
    __host__ = "https://marketplace-api.wildberries.ru"
    __sandbox_host__ = "https://marketplace-api-sandbox.wildberries.ru"
    __rate_limits__ = {"all": (4000, 20)}
    __body_fields__ = {"orders": "orders"}

    height: int
    """Высота стикера"""
    orders: list[int]
    """Список ID сборочных заданий"""
    type_: str
    """Тип стикера"""
    width: int
    """Ширина стикера"""


class GetPasses(WBMethod[list[Pass]]):
    """Получить список пропусков

    GET /api/v3/passes
    """

    __path__ = "/api/v3/passes"
    __http_method__ = "GET"
    __returns__ = list[Pass]
    __scope__ = Scope.MARKETPLACE
    __host__ = "https://marketplace-api.wildberries.ru"
    __sandbox_host__ = "https://marketplace-api-sandbox.wildberries.ru"
    __rate_limits__ = {"all": (4000, 20)}


class GetPassesOffices(WBMethod[list[PassOffice]]):
    """Получить список складов, для которых требуется пропуск

    GET /api/v3/passes/offices
    """

    __path__ = "/api/v3/passes/offices"
    __http_method__ = "GET"
    __returns__ = list[PassOffice]
    __scope__ = Scope.MARKETPLACE
    __host__ = "https://marketplace-api.wildberries.ru"
    __sandbox_host__ = "https://marketplace-api-sandbox.wildberries.ru"
    __rate_limits__ = {"all": (4000, 20)}


class GetSettingsAutoreturns(WBMethod[GetSettingsAutoreturnsResponse]):
    """Получить настройки автовозврата продавца

    GET /api/marketplace/v3/fbs/settings/autoreturns
    """

    __path__ = "/api/marketplace/v3/fbs/settings/autoreturns"
    __http_method__ = "GET"
    __returns__ = GetSettingsAutoreturnsResponse
    __scope__ = Scope.MARKETPLACE
    __host__ = "https://marketplace-api.wildberries.ru"
    __rate_limits__ = {"all": (4000, 20)}


class GetSettingsAutoreturnsItems(WBMethod[GetSettingsAutoreturnsItemsResponse]):
    """Получить настройки автовозврата товаров

    POST /api/marketplace/v3/fbs/settings/autoreturns/items
    """

    __path__ = "/api/marketplace/v3/fbs/settings/autoreturns/items"
    __http_method__ = "POST"
    __returns__ = GetSettingsAutoreturnsItemsResponse
    __scope__ = Scope.MARKETPLACE
    __host__ = "https://marketplace-api.wildberries.ru"
    __rate_limits__ = {"all": (4000, 20)}
    __body_fields__ = {"chrt_ids": "chrtIds"}

    chrt_ids: list[int]
    """Список ID размеров товаров в системе WB"""


class GetSettingsAutoreturnsSubcategoriesRestricted(
    WBMethod[GetSettingsAutoreturnsSubcategoriesRestrictedResponse]
):
    """Получить предметы, которые не хранятся на складах WB

    GET /api/marketplace/v3/fbs/settings/autoreturns/subcategories/restricted
    """

    __path__ = "/api/marketplace/v3/fbs/settings/autoreturns/subcategories/restricted"
    __http_method__ = "GET"
    __returns__ = GetSettingsAutoreturnsSubcategoriesRestrictedResponse
    __query_params__ = {"next_": "next", "limit": "limit"}
    __scope__ = Scope.MARKETPLACE
    __host__ = "https://marketplace-api.wildberries.ru"
    __rate_limits__ = {"all": (4000, 20)}
    __paginate__ = "next"
    __items__ = "data"

    limit: int
    """Количество предметов в ответе"""
    next_: int
    """Параметр пагинации. Устанавливает значение, с которого надо получить следующий пакет данных.
    Для получения полного списка данных должен быть равен `0` в первом …
    """


class GetShippingPoints(WBMethod[ShippingPointsResponse]):
    """Получить список пунктов отгрузки поставок

    GET /api/marketplace/v3/fbs/shipping-points
    """

    __path__ = "/api/marketplace/v3/fbs/shipping-points"
    __http_method__ = "GET"
    __returns__ = ShippingPointsResponse
    __query_params__ = {"city": "city", "cargo_type": "cargoType"}
    __scope__ = Scope.MARKETPLACE
    __host__ = "https://marketplace-api.wildberries.ru"
    __rate_limits__ = {"all": (4000, 20)}

    cargo_type: int
    """Тип товара, который принимает пункт отгрузки:   - `1` — малогабаритный товар (МГТ)   - `2` —
    сверхгабаритный товар (СГТ)   - `3` — крупногабаритный товар (КГТ+)
    """
    city: str
    """Населённый пункт отгрузки поставки, кириллица"""


class GetStatusHistory(WBMethod[GetStatusHistoryResponse]):
    """История статусов для сборочных заданий трансграничных поставок

    POST /api/v3/orders/status/history
    """

    __path__ = "/api/v3/orders/status/history"
    __http_method__ = "POST"
    __returns__ = GetStatusHistoryResponse
    __scope__ = Scope.MARKETPLACE
    __host__ = "https://marketplace-api.wildberries.ru"
    __sandbox_host__ = "https://marketplace-api-sandbox.wildberries.ru"
    __rate_limits__ = {"all": (4000, 20)}
    __items__ = "orders"
    __body_fields__ = {"orders": "orders"}

    orders: list[int] | None = None
    """ID сборочных заданий"""


class GetStickersCrossBorder(WBMethod[GetStickersCrossBorderResponse]):
    """Получить стикеры сборочных заданий трансграничных поставок

    POST /api/v3/orders/stickers/cross-border
    """

    __path__ = "/api/v3/orders/stickers/cross-border"
    __http_method__ = "POST"
    __returns__ = GetStickersCrossBorderResponse
    __scope__ = Scope.MARKETPLACE
    __host__ = "https://marketplace-api.wildberries.ru"
    __rate_limits__ = {"all": (4000, 20)}
    __body_fields__ = {"orders": "orders"}
    __body_required__ = True

    orders: list[int] | None = None
    """Список ID сборочных заданий"""


class GetSupplies(WBMethod[GetSuppliesResponse]):
    """Получить список поставок

    GET /api/v3/supplies
    """

    __path__ = "/api/v3/supplies"
    __http_method__ = "GET"
    __returns__ = GetSuppliesResponse
    __query_params__ = {"limit": "limit", "next_": "next"}
    __scope__ = Scope.MARKETPLACE
    __host__ = "https://marketplace-api.wildberries.ru"
    __sandbox_host__ = "https://marketplace-api-sandbox.wildberries.ru"
    __rate_limits__ = {"all": (4000, 20)}
    __paginate__ = "next"
    __items__ = "supplies"

    limit: int
    """Параметр пагинации. Устанавливает предельное количество возвращаемых данных."""
    next_: int
    """Параметр пагинации. Устанавливает значение, с которого надо получить следующий пакет данных.
    Для получения полного списка данных должен быть равен `0` в первом …
    """


class GetSuppliesBarcode(WBMethod[GetSuppliesBarcodeResponse]):
    """Получить QR-код поставки

    GET /api/v3/supplies/{supplyId}/barcode
    """

    __path__ = "/api/v3/supplies/{supplyId}/barcode"
    __http_method__ = "GET"
    __returns__ = GetSuppliesBarcodeResponse
    __path_params__ = ("supplyId",)
    __query_params__ = {"type_": "type"}
    __scope__ = Scope.MARKETPLACE
    __host__ = "https://marketplace-api.wildberries.ru"
    __sandbox_host__ = "https://marketplace-api-sandbox.wildberries.ru"
    __rate_limits__ = {"all": (4000, 20)}

    supply_id: str | int
    """ID поставки"""
    type_: str
    """Тип стикера"""


class GetSuppliesById(WBMethod[Supply]):
    """Получить информацию о поставке

    GET /api/v3/supplies/{supplyId}
    """

    __path__ = "/api/v3/supplies/{supplyId}"
    __http_method__ = "GET"
    __returns__ = Supply
    __path_params__ = ("supplyId",)
    __scope__ = Scope.MARKETPLACE
    __host__ = "https://marketplace-api.wildberries.ru"
    __sandbox_host__ = "https://marketplace-api-sandbox.wildberries.ru"
    __rate_limits__ = {"all": (4000, 20)}

    supply_id: str | int
    """ID поставки"""


class GetSuppliesOrderIds(WBMethod[V3SupplyOrderIDsAPI]):
    """Получить ID сборочных заданий поставки

    GET /api/marketplace/v3/supplies/{supplyId}/order-ids
    """

    __path__ = "/api/marketplace/v3/supplies/{supplyId}/order-ids"
    __http_method__ = "GET"
    __returns__ = V3SupplyOrderIDsAPI
    __path_params__ = ("supplyId",)
    __scope__ = Scope.MARKETPLACE
    __host__ = "https://marketplace-api.wildberries.ru"
    __sandbox_host__ = "https://marketplace-api-sandbox.wildberries.ru"
    __rate_limits__ = {"all": (4000, 20)}

    supply_id: str | int
    """ID поставки"""


class GetSuppliesOrdersReshipment(WBMethod[GetSuppliesOrdersReshipmentResponse]):
    """Получить все сборочные задания для повторной отгрузки

    GET /api/v3/supplies/orders/reshipment
    """

    __path__ = "/api/v3/supplies/orders/reshipment"
    __http_method__ = "GET"
    __returns__ = GetSuppliesOrdersReshipmentResponse
    __scope__ = Scope.MARKETPLACE
    __host__ = "https://marketplace-api.wildberries.ru"
    __sandbox_host__ = "https://marketplace-api-sandbox.wildberries.ru"
    __rate_limits__ = {"all": (4000, 20)}
    __items__ = "orders"


class GetSuppliesShippingPoints(WBMethod[SupplyDispatchPointsResponse]):
    """Получить список пунктов отгрузки поставки

    GET /api/marketplace/v3/fbs/supplies/{supplyId}/shipping-points
    """

    __path__ = "/api/marketplace/v3/fbs/supplies/{supplyId}/shipping-points"
    __http_method__ = "GET"
    __returns__ = SupplyDispatchPointsResponse
    __path_params__ = ("supplyId",)
    __query_params__ = {"city": "city", "office_type": "officeType", "shipping_dt": "shippingDt"}
    __scope__ = Scope.MARKETPLACE
    __host__ = "https://marketplace-api.wildberries.ru"
    __rate_limits__ = {"all": (4000, 20)}

    city: str
    """Населённый пункт отгрузки поставки, кириллица"""
    office_type: str
    """Тип пункта отгрузки. Укажите значения через запятую:   - `sc` — сортировочный центр   - `sw`
    — склад   - `pp` — пункт выдачи заказов (ПВЗ) …
    """
    supply_id: str | int
    """ID поставки"""
    shipping_dt: str | None = None
    """Планируемая дата отгрузки поставки в формате `YYYY-MM-DD`. Обязательно для заказов МГТ
    (`"cargoType":1`) и КГТ+ (`"cargoType":3`). …
    """


class GetSuppliesTrbx(WBMethod[GetSuppliesTrbxResponse]):
    """Получить список грузомест поставки

    GET /api/v3/supplies/{supplyId}/trbx
    """

    __path__ = "/api/v3/supplies/{supplyId}/trbx"
    __http_method__ = "GET"
    __returns__ = GetSuppliesTrbxResponse
    __path_params__ = ("supplyId",)
    __scope__ = Scope.MARKETPLACE
    __host__ = "https://marketplace-api.wildberries.ru"
    __sandbox_host__ = "https://marketplace-api-sandbox.wildberries.ru"
    __rate_limits__ = {"all": (4000, 20)}

    supply_id: str | int
    """ID поставки"""


class GetSuppliesTrbxStickers(WBMethod[GetSuppliesTrbxStickersResponse]):
    """Получить стикеры грузомест поставки

    POST /api/v3/supplies/{supplyId}/trbx/stickers
    """

    __path__ = "/api/v3/supplies/{supplyId}/trbx/stickers"
    __http_method__ = "POST"
    __returns__ = GetSuppliesTrbxStickersResponse
    __path_params__ = ("supplyId",)
    __query_params__ = {"type_": "type"}
    __scope__ = Scope.MARKETPLACE
    __host__ = "https://marketplace-api.wildberries.ru"
    __sandbox_host__ = "https://marketplace-api-sandbox.wildberries.ru"
    __rate_limits__ = {"all": (4000, 20)}
    __body_fields__ = {"trbx_ids": "trbxIds"}

    supply_id: str | int
    """ID поставки"""
    trbx_ids: list[str]
    """Список ID грузомест, по которым необходимо вернуть стикеры"""
    type_: str
    """Формат стикера"""


class GetSuppliesWaybillStatus(WBMethod[GetSuppliesWaybillStatusResponse]):
    """Получить статусы обработки ЭТрН поставок

    POST /api/marketplace/v3/fbs/supplies/waybill/status
    """

    __path__ = "/api/marketplace/v3/fbs/supplies/waybill/status"
    __http_method__ = "POST"
    __returns__ = GetSuppliesWaybillStatusResponse
    __scope__ = Scope.MARKETPLACE
    __host__ = "https://marketplace-api.wildberries.ru"
    __rate_limits__ = {"all": (4000, 20)}
    __body_fields__ = {"supply_ids": "supplyIds"}
    __body_required__ = True

    supply_ids: list[str]
    """ID поставок"""


class SetMetaCustomsDeclaration(WBMethod[None]):
    """Закрепить номер ДТ за сборочным заданием

    PUT /api/marketplace/v3/orders/{orderId}/meta/customs-declaration
    """

    __path__ = "/api/marketplace/v3/orders/{orderId}/meta/customs-declaration"
    __http_method__ = "PUT"
    __returns__ = None
    __path_params__ = ("orderId",)
    __scope__ = Scope.MARKETPLACE
    __host__ = "https://marketplace-api.wildberries.ru"
    __sandbox_host__ = "https://marketplace-api-sandbox.wildberries.ru"
    __rate_limits__ = {"all": (1200, 20)}
    __body_fields__ = {"customs_declaration": "customsDeclaration"}
    __body_required__ = True

    customs_declaration: str
    """Номер ДТ"""
    order_id: str | int
    """ID сборочного задания"""


class SetMetaExpiration(WBMethod[None]):
    """Закрепить за сборочным заданием срок годности товара

    PUT /api/v3/orders/{orderId}/meta/expiration
    """

    __path__ = "/api/v3/orders/{orderId}/meta/expiration"
    __http_method__ = "PUT"
    __returns__ = None
    __path_params__ = ("orderId",)
    __scope__ = Scope.MARKETPLACE
    __host__ = "https://marketplace-api.wildberries.ru"
    __sandbox_host__ = "https://marketplace-api-sandbox.wildberries.ru"
    __rate_limits__ = {"all": (1200, 20)}
    __body_fields__ = {"expiration": "expiration"}
    __body_required__ = True

    expiration: str
    """Дата, до которой годен товар. Не менее 30 дней с текущей даты"""
    order_id: str | int
    """ID сборочного задания"""


class SetMetaGtin(WBMethod[None]):
    """Закрепить GTIN за сборочным заданием

    PUT /api/v3/orders/{orderId}/meta/gtin
    """

    __path__ = "/api/v3/orders/{orderId}/meta/gtin"
    __http_method__ = "PUT"
    __returns__ = None
    __path_params__ = ("orderId",)
    __scope__ = Scope.MARKETPLACE
    __host__ = "https://marketplace-api.wildberries.ru"
    __sandbox_host__ = "https://marketplace-api-sandbox.wildberries.ru"
    __rate_limits__ = {"all": (1200, 20)}
    __body_fields__ = {"gtin": "gtin"}
    __body_required__ = True

    gtin: str
    """GTIN"""
    order_id: str | int
    """ID сборочного задания"""


class SetMetaImei(WBMethod[None]):
    """Закрепить IMEI за сборочным заданием

    PUT /api/v3/orders/{orderId}/meta/imei
    """

    __path__ = "/api/v3/orders/{orderId}/meta/imei"
    __http_method__ = "PUT"
    __returns__ = None
    __path_params__ = ("orderId",)
    __scope__ = Scope.MARKETPLACE
    __host__ = "https://marketplace-api.wildberries.ru"
    __sandbox_host__ = "https://marketplace-api-sandbox.wildberries.ru"
    __rate_limits__ = {"all": (1200, 20)}
    __body_fields__ = {"imei": "imei"}
    __body_required__ = True

    imei: str
    """IMEI"""
    order_id: str | int
    """ID сборочного задания"""


class SetMetaSgtin(WBMethod[None]):
    """Закрепить код маркировки Честного знака за сборочным заданием

    PUT /api/v3/orders/{orderId}/meta/sgtin
    """

    __path__ = "/api/v3/orders/{orderId}/meta/sgtin"
    __http_method__ = "PUT"
    __returns__ = None
    __path_params__ = ("orderId",)
    __scope__ = Scope.MARKETPLACE
    __host__ = "https://marketplace-api.wildberries.ru"
    __sandbox_host__ = "https://marketplace-api-sandbox.wildberries.ru"
    __rate_limits__ = {"all": (1200, 20)}
    __body_fields__ = {"sgtins": "sgtins"}
    __body_required__ = True

    order_id: str | int
    """ID сборочного задания"""
    sgtins: list[str]
    """Массив кодов маркировки Честного знака. Вы можете передать коды маркировки:   - полностью —
    с GS-разделителями и кодом проверки подлинности (криптохвостом) …
    """


class SetMetaUin(WBMethod[None]):
    """Закрепить УИН за сборочным заданием

    PUT /api/v3/orders/{orderId}/meta/uin
    """

    __path__ = "/api/v3/orders/{orderId}/meta/uin"
    __http_method__ = "PUT"
    __returns__ = None
    __path_params__ = ("orderId",)
    __scope__ = Scope.MARKETPLACE
    __host__ = "https://marketplace-api.wildberries.ru"
    __sandbox_host__ = "https://marketplace-api-sandbox.wildberries.ru"
    __rate_limits__ = {"all": (1200, 20)}
    __body_fields__ = {"uin": "uin"}
    __body_required__ = True

    order_id: str | int
    """ID сборочного задания"""
    uin: str
    """УИН"""


class SetSuppliesShippingMethod(WBMethod[UpdateSuppliesDispatchMethodResponse]):
    """Установить параметры отгрузки поставок

    PATCH /api/marketplace/v3/fbs/supplies/shipping-method
    """

    __path__ = "/api/marketplace/v3/fbs/supplies/shipping-method"
    __http_method__ = "PATCH"
    __returns__ = UpdateSuppliesDispatchMethodResponse
    __scope__ = Scope.MARKETPLACE
    __host__ = "https://marketplace-api.wildberries.ru"
    __rate_limits__ = {"all": (4000, 20)}
    __body_fields__ = {"data": "data"}
    __body_required__ = True

    data: list[UpdateSupplyShippingMethod]
    """Не более 100 элементов, не менее 1 элемент"""


class SetSuppliesWaybill(WBMethod[UpdateSuppliesWaybillResponse]):
    """Установить ID ЭТрН поставок

    PATCH /api/marketplace/v3/fbs/supplies/waybill
    """

    __path__ = "/api/marketplace/v3/fbs/supplies/waybill"
    __http_method__ = "PATCH"
    __returns__ = UpdateSuppliesWaybillResponse
    __scope__ = Scope.MARKETPLACE
    __host__ = "https://marketplace-api.wildberries.ru"
    __rate_limits__ = {"all": (4000, 20)}
    __body_fields__ = {"data": "data"}
    __body_required__ = True

    data: list[UpdateSupplyWaybill]
    """Не более 100 элементов, не менее 1 элемент"""


class UpdatePasses(WBMethod[None]):
    """Обновить пропуск

    PUT /api/v3/passes/{passId}
    """

    __path__ = "/api/v3/passes/{passId}"
    __http_method__ = "PUT"
    __returns__ = None
    __path_params__ = ("passId",)
    __scope__ = Scope.MARKETPLACE
    __host__ = "https://marketplace-api.wildberries.ru"
    __sandbox_host__ = "https://marketplace-api-sandbox.wildberries.ru"
    __rate_limits__ = {"all": (4000, 20)}
    __body_fields__ = {
        "first_name": "firstName",
        "last_name": "lastName",
        "car_model": "carModel",
        "car_number": "carNumber",
        "office_id": "officeId",
    }
    __body_required__ = True

    car_model: str
    """Марка машины"""
    car_number: str
    """Номер машины"""
    first_name: str
    """Имя водителя"""
    last_name: str
    """Фамилия водителя"""
    office_id: int
    """ID склада"""
    pass_id: str | int
    """ID пропуска"""


class UpdateSettingsAutoreturn(WBMethod[None]):
    """Обновить настройки автовозврата продавца

    PATCH /api/marketplace/v3/fbs/settings/autoreturns
    """

    __path__ = "/api/marketplace/v3/fbs/settings/autoreturns"
    __http_method__ = "PATCH"
    __returns__ = None
    __scope__ = Scope.MARKETPLACE
    __host__ = "https://marketplace-api.wildberries.ru"
    __rate_limits__ = {"all": (4000, 20)}
    __body_fields__ = {"type_": "type"}

    type_: str
    """Тип автовозврата малогабаритных товаров: …"""


class UpdateSettingsAutoreturnsItem(WBMethod[UpdateSettingsAutoreturnsItemResponse]):
    """Обновить настройки автовозврата товаров

    PATCH /api/marketplace/v3/fbs/settings/autoreturns/items
    """

    __path__ = "/api/marketplace/v3/fbs/settings/autoreturns/items"
    __http_method__ = "PATCH"
    __returns__ = UpdateSettingsAutoreturnsItemResponse
    __scope__ = Scope.MARKETPLACE
    __host__ = "https://marketplace-api.wildberries.ru"
    __rate_limits__ = {"all": (4000, 20)}
    __body_fields__ = {"chrt_ids": "chrtIds", "type_": "type"}

    chrt_ids: list[int]
    """Список ID размеров товаров в системе WB"""
    type_: str
    """Тип автовозврата малогабаритных товаров:   - `byWarehouse` — все товары отправляются на
    склад WB …
    """


class UpdateSuppliesDeliver(WBMethod[None]):
    """Передать поставку в доставку

    PATCH /api/v3/supplies/{supplyId}/deliver
    """

    __path__ = "/api/v3/supplies/{supplyId}/deliver"
    __http_method__ = "PATCH"
    __returns__ = None
    __path_params__ = ("supplyId",)
    __scope__ = Scope.MARKETPLACE
    __host__ = "https://marketplace-api.wildberries.ru"
    __sandbox_host__ = "https://marketplace-api-sandbox.wildberries.ru"
    __rate_limits__ = {"all": (4000, 20)}

    supply_id: str | int
    """ID поставки"""


class UpdateSuppliesOrder(WBMethod[None]):
    """Добавить сборочные задания к поставке

    PATCH /api/marketplace/v3/supplies/{supplyId}/orders
    """

    __path__ = "/api/marketplace/v3/supplies/{supplyId}/orders"
    __http_method__ = "PATCH"
    __returns__ = None
    __path_params__ = ("supplyId",)
    __scope__ = Scope.MARKETPLACE
    __host__ = "https://marketplace-api.wildberries.ru"
    __sandbox_host__ = "https://marketplace-api-sandbox.wildberries.ru"
    __rate_limits__ = {"all": (4000, 20)}
    __body_fields__ = {"orders": "orders"}
    __body_required__ = True

    supply_id: str | int
    """ID поставки"""
    orders: list[int] | None = None
    """ID сборочных заданий"""


class UpdateSuppliesOrdersTransfer(WBMethod[V3TransferOrdersToAssemblyResponse]):
    """Перевести сборочные задания из доставки на сборку

    PATCH /api/marketplace/v3/fbs/supplies/{supplyId}/orders/transfer
    """

    __path__ = "/api/marketplace/v3/fbs/supplies/{supplyId}/orders/transfer"
    __http_method__ = "PATCH"
    __returns__ = V3TransferOrdersToAssemblyResponse
    __path_params__ = ("supplyId",)
    __scope__ = Scope.MARKETPLACE
    __host__ = "https://marketplace-api.wildberries.ru"
    __rate_limits__ = {"all": (4000, 20)}
    __body_fields__ = {"order_ids": "orderIds", "new_supply_id": "newSupplyId"}
    __body_required__ = True

    new_supply_id: str
    """ID поставки, в которую будут перемещены сборочные задания. Поставка не должна быть в
    доставке
    """
    order_ids: list[int]
    """Список ID сборочных заданий, которые нужно перевести на сборку"""
    supply_id: str | int
    """ID поставки, из которой будут перемещены заказы"""
