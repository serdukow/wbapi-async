# @generated
# This file was auto-generated. Do not edit by hand.

from __future__ import annotations

from typing import Any

from ..client.method import WBMethod
from ..utils.token import Scope
from .models import (
    CreateAdvertBidsMinResponse,
    CreateCalendarPromotionsUploadResponse,
    CreateSupplierNmsResponseItem,
    FullStatsItem,
    GetAdvertResponse,
    GetAdvertsModel,
    GetAdvertsResponseItem,
    GetBalanceResponse,
    GetBudgetResponse,
    GetCalendarPromotionsDetailsResponse,
    GetCalendarPromotionsNomenclaturesResponse,
    GetCalendarPromotionsResponse,
    GetCountResponse,
    GetNormqueryStatsItemsItem,
    GetPaymentsResponseItem,
    GetPromotionCountResponse,
    GetSupplierSubjectsResponseItem,
    GetUpdResponseItem,
    RequestWithDate,
    ResponseWithReturn,
    StatInterval,
    UpdateAdvertBidBidsItem,
    UpdateAdvertBidResponse,
    UpdateAuctionNmsNmsItem,
    UpdateAuctionNmsResponse,
    UpdateAuctionPlacementPlacementsItem,
    V0BidsRecommendationsCpmResponse1,
    V0DeleteNormQueryBidsRequestItem,
    V0GetDailyLimitsResponse,
    V0GetNormQueryBidsRequestItem,
    V0GetNormQueryBidsResponse,
    V0GetNormQueryListRequestItem,
    V0GetNormQueryListResponse,
    V0GetNormQueryMinusRequestItem,
    V0GetNormQueryMinusResponse,
    V0GetNormQueryStatsResponse,
    V0PositionsResponse,
    V0PutDailyLimitsResponse,
    V0SetNormQueryBidsRequestItem,
    V1GetNormQueryStatsResponse,
    V1SetNormQueryBidsRequestItem,
    V1SetNormQueryBidsResponse,
    V2BudgetResponse,
    V2GetConfigResponse,
    V3GetAdvertsResponse,
    V4FullStatsResponse,
)


class CreateAdvertBidsMin(WBMethod[CreateAdvertBidsMinResponse]):
    """Минимальные ставки для карточек товаров

    POST /api/advert/v1/bids/min
    """

    __path__ = "/api/advert/v1/bids/min"
    __http_method__ = "POST"
    __returns__ = CreateAdvertBidsMinResponse
    __scope__ = Scope.PROMOTION
    __host__ = "https://advert-api.wildberries.ru"
    __rate_limits__ = {
        "personal": (15000, 5),
        "service": (15000, 5),
        "basic_secret": (15000, 5),
        "basic": (720000, 1),
    }
    __body_fields__ = {
        "advert_id": "advert_id",
        "nm_ids": "nm_ids",
        "payment_type": "payment_type",
        "placement_types": "placement_types",
    }
    __body_required__ = True

    advert_id: int
    """ID кампании"""
    nm_ids: list[int]
    """Список артикулов WB"""
    payment_type: str
    """Тип оплаты:       - `cpm` — за показы       - `cpc` — за клик"""
    placement_types: list[str]
    """Места размещения:   - `search` — поиск   - `recommendation` — рекомендации   - `combined` —
    поиск и рекомендации
    """


class CreateBudgetDeposit(WBMethod[ResponseWithReturn]):
    """Пополнение бюджета кампании

    POST /adv/v1/budget/deposit
    """

    __path__ = "/adv/v1/budget/deposit"
    __http_method__ = "POST"
    __returns__ = ResponseWithReturn
    __query_params__ = {"id_": "id"}
    __scope__ = Scope.PROMOTION
    __host__ = "https://advert-api.wildberries.ru"
    __rate_limits__ = {
        "personal": (5000, 5),
        "service": (5000, 5),
        "basic_secret": (5000, 5),
        "basic": (720000, 1),
    }
    __body_fields__ = {
        "sum": "sum",
        "cashback_sum": "cashback_sum",
        "cashback_percent": "cashback_percent",
        "type_": "type",
        "return_": "return",
    }
    __body_required__ = True

    id_: int
    """ID кампании"""
    cashback_percent: int | None = None
    """Процент от суммы пополнения, который можно пополнить промо-бонусами. Нужно указать значение
    поля percent из ответа метода получения баланса …
    """
    cashback_sum: int | None = None
    """Сумма пополнения бюджета промо-бонусами. …"""
    return_: bool | None = None
    """Флаг возврата ответа (`true` — в ответе вернется обновлённый размер бюджета кампании,
    `false` или не указать параметр вообще — не вернётся.)
    """
    sum: int | None = None
    """Общая сумма пополнения бюджета в базовых единицах валюты профиля продавца"""
    type_: int | None = None
    """Тип источника пополнения: - `0` — Счёт - `1` — Баланс - `3` — Бонусы"""


class CreateCalendarPromotionsUpload(WBMethod[CreateCalendarPromotionsUploadResponse]):
    """Добавить товар в акцию

    POST /api/v1/calendar/promotions/upload
    """

    __path__ = "/api/v1/calendar/promotions/upload"
    __http_method__ = "POST"
    __returns__ = CreateCalendarPromotionsUploadResponse
    __scope__ = Scope.PRICES
    __host__ = "https://dp-calendar-api.wildberries.ru"
    __rate_limits__ = {
        "personal": (3000, 5),
        "service": (3000, 5),
        "basic_secret": (3000, 5),
        "basic": (3600000, 1),
    }
    __items__ = "data"


class CreateNormqueryList(WBMethod[V0GetNormQueryListResponse]):
    """Списки активных и неактивных поисковых кластеров

    POST /adv/v0/normquery/list
    """

    __path__ = "/adv/v0/normquery/list"
    __http_method__ = "POST"
    __returns__ = V0GetNormQueryListResponse
    __scope__ = Scope.PROMOTION
    __host__ = "https://advert-api.wildberries.ru"
    __rate_limits__ = {
        "personal": (2000, 10),
        "service": (2000, 10),
        "basic_secret": (2000, 10),
        "basic": (720000, 1),
    }
    __items__ = "items"
    __body_fields__ = {"items": "items"}
    __body_required__ = True

    items: list[V0GetNormQueryListRequestItem]
    """Не более 100 элементов"""


class CreateNormquerySetMinus(WBMethod[None]):
    """Установка и удаление минус-фраз

    POST /adv/v0/normquery/set-minus
    """

    __path__ = "/adv/v0/normquery/set-minus"
    __http_method__ = "POST"
    __returns__ = None
    __scope__ = Scope.PROMOTION
    __host__ = "https://advert-api.wildberries.ru"
    __rate_limits__ = {
        "personal": (2000, 10),
        "service": (2000, 10),
        "basic_secret": (2000, 10),
        "basic": (720000, 1),
    }
    __body_fields__ = {"advert_id": "advert_id", "nm_id": "nm_id", "norm_queries": "norm_queries"}
    __body_required__ = True

    advert_id: int
    """ID кампании"""
    nm_id: int
    """Артикул WB"""
    norm_queries: list[str]
    """Не более 1000 элементов"""


class CreateRename(WBMethod[None]):
    """Переименование кампании

    POST /adv/v0/rename
    """

    __path__ = "/adv/v0/rename"
    __http_method__ = "POST"
    __returns__ = None
    __scope__ = Scope.PROMOTION
    __host__ = "https://advert-api.wildberries.ru"
    __rate_limits__ = {
        "personal": (1000, 5),
        "service": (1000, 5),
        "basic_secret": (1000, 5),
        "basic": (1800000, 1),
    }
    __body_fields__ = {"advert_id": "advertId", "name": "name"}

    advert_id: int
    """ID кампании, в которой меняется название"""
    name: str
    """Новое название (максимум 100 символов)"""


class CreateSeacatSaveAd(WBMethod[int]):
    """Создать кампанию

    POST /adv/v2/seacat/save-ad
    """

    __path__ = "/adv/v2/seacat/save-ad"
    __http_method__ = "POST"
    __returns__ = int
    __scope__ = Scope.PROMOTION
    __host__ = "https://advert-api.wildberries.ru"
    __rate_limits__ = {
        "personal": (60000, 5),
        "service": (60000, 5),
        "basic_secret": (60000, 5),
        "basic": (720000, 1),
    }
    __body_fields__ = {
        "name": "name",
        "nms": "nms",
        "bid_type": "bid_type",
        "payment_type": "payment_type",
        "placement_types": "placement_types",
    }

    name: str
    """Название кампании"""
    bid_type: str | None = "manual"
    """Тип ставки:   - `manual` — ручная   - `unified` — единая"""
    nms: list[int] | None = None
    """Карточки товаров для кампании. Доступные карточки товаров можно получить с помощью метода
    Карточки товаров для кампаний. Максимум 50 товаров (`nm`)
    """
    payment_type: str | None = "cpm"
    """Тип оплаты: - `cpm` — за показы - `cpc` — за клик. При создании с этим типом оплаты в
    кампании автоматически устанавливается минимальная ставка
    """
    placement_types: list[str] | None = None
    """Места размещения:   - `search` — в поиске   - `recommendations` — в рекомендациях  Укажите
    только для кампании с ручной ставкой
    """


class CreateSupplierNms(WBMethod[list[CreateSupplierNmsResponseItem]]):
    """Карточки товаров для кампаний

    POST /adv/v2/supplier/nms
    """

    __path__ = "/adv/v2/supplier/nms"
    __http_method__ = "POST"
    __returns__ = list[CreateSupplierNmsResponseItem]
    __scope__ = Scope.PROMOTION
    __host__ = "https://advert-api.wildberries.ru"
    __rate_limits__ = {
        "personal": (60000, 5),
        "service": (60000, 5),
        "basic_secret": (60000, 5),
        "basic": (1800000, 1),
    }

    body: list[int] | list[Any] | dict[str, Any]


class DeleteCampaign(WBMethod[None]):
    """Удаление кампании

    GET /adv/v0/delete
    """

    __path__ = "/adv/v0/delete"
    __http_method__ = "GET"
    __returns__ = None
    __query_params__ = {"id_": "id"}
    __scope__ = Scope.PROMOTION
    __host__ = "https://advert-api.wildberries.ru"
    __rate_limits__ = {
        "personal": (1000, 5),
        "service": (1000, 5),
        "basic_secret": (1000, 5),
        "basic": (720000, 1),
    }

    id_: int
    """ID кампании"""


class DeleteNormqueryBid(WBMethod[None]):
    """Удалить ставки поисковых кластеров

    DELETE /adv/v0/normquery/bids
    """

    __path__ = "/adv/v0/normquery/bids"
    __http_method__ = "DELETE"
    __returns__ = None
    __scope__ = Scope.PROMOTION
    __host__ = "https://advert-api.wildberries.ru"
    __rate_limits__ = {
        "personal": (2000, 10),
        "service": (2000, 10),
        "basic_secret": (2000, 10),
        "basic": (720000, 1),
    }
    __body_fields__ = {"bids": "bids"}
    __body_required__ = True

    bids: list[V0DeleteNormQueryBidsRequestItem]
    """Не более 100 элементов"""


class GetAdvert(WBMethod[GetAdvertResponse]):
    """Информация о медиакампании

    GET /adv/v1/advert
    """

    __path__ = "/adv/v1/advert"
    __http_method__ = "GET"
    __returns__ = GetAdvertResponse
    __query_params__ = {"id_": "id"}
    __scope__ = Scope.PROMOTION
    __host__ = "https://advert-media-api.wildberries.ru"
    __rate_limits__ = {
        "personal": (1000, 10),
        "service": (1000, 10),
        "basic_secret": (1000, 10),
        "basic": (720000, 1),
    }
    __items__ = "items"

    id_: int
    """ID медиакампании"""


class GetAdvertAdverts(WBMethod[GetAdvertsModel]):
    """Информация о кампаниях

    GET /api/advert/v2/adverts
    """

    __path__ = "/api/advert/v2/adverts"
    __http_method__ = "GET"
    __returns__ = GetAdvertsModel
    __query_params__ = {"ids": "ids", "statuses": "statuses", "payment_type": "payment_type"}
    __scope__ = Scope.PROMOTION
    __host__ = "https://advert-api.wildberries.ru"
    __rate_limits__ = {
        "personal": (1000, 5),
        "service": (1000, 5),
        "basic_secret": (1000, 5),
        "basic": (3600000, 1),
    }

    ids: str | None = None
    """ID кампаний, максимум 50"""
    payment_type: str | None = None
    """Тип оплаты: - `cpm` — за показы - `cpc` — за клик"""
    statuses: str | None = None
    """Статусы кампаний: - `-1` — удалена, процесс удаления будет завершён в течение 10 минут - `4`
    — готова к запуску - `7` — завершена - `8` — отменена …
    """


class GetAdvertAdvertsV3(WBMethod[V3GetAdvertsResponse]):
    """Информация о кампаниях

    GET /api/advert/v3/adverts
    """

    __path__ = "/api/advert/v3/adverts"
    __http_method__ = "GET"
    __returns__ = V3GetAdvertsResponse
    __query_params__ = {
        "advert_ids": "advertIds",
        "statuses": "statuses",
        "next_": "next",
        "limit": "limit",
        "payment_type": "paymentType",
    }
    __scope__ = Scope.PROMOTION
    __host__ = "https://advert-api.wildberries.ru"
    __rate_limits__ = {
        "personal": (1000, 5),
        "service": (1000, 5),
        "basic_secret": (1000, 5),
        "basic": (3600000, 1),
    }
    __paginate__ = "next"

    advert_ids: str | None = None
    """ID кампаний"""
    limit: int | None = 50
    """Количество кампаний в ответе"""
    next_: str | None = ""
    """Параметр пагинации"""
    payment_type: str | None = None
    """Тип оплаты: - `cpm` — за показы - `cpc` — за клик"""
    statuses: str | None = None
    """Статусы кампаний: - `4` — готова к запуску - `7` — кампания завершена - `9` — идут показы -
    `11` — кампания на паузе
    """


class GetAdvertBidsRecommendations(WBMethod[V0BidsRecommendationsCpmResponse1]):
    """Рекомендуемые ставки для карточек товаров и поисковых кластеров

    GET /api/advert/v0/bids/recommendations
    """

    __path__ = "/api/advert/v0/bids/recommendations"
    __http_method__ = "GET"
    __returns__ = V0BidsRecommendationsCpmResponse1
    __query_params__ = {"nm_id": "nmId", "advert_id": "advertId"}
    __scope__ = Scope.PROMOTION
    __host__ = "https://advert-api.wildberries.ru"
    __rate_limits__ = {
        "personal": (60000, 5),
        "service": (60000, 5),
        "basic_secret": (60000, 5),
        "basic": (180000, 1),
    }

    advert_id: int
    """ID кампании"""
    nm_id: int
    """Артикул WB"""


class GetAdvertBudget(WBMethod[V2BudgetResponse]):
    """Остатки бюджетов кампаний

    POST /api/advert/v2/budget
    """

    __path__ = "/api/advert/v2/budget"
    __http_method__ = "POST"
    __returns__ = V2BudgetResponse
    __scope__ = Scope.PROMOTION
    __host__ = "https://advert-api.wildberries.ru"
    __rate_limits__ = {
        "personal": (12000, 4),
        "service": (12000, 4),
        "basic_secret": (12000, 4),
        "basic": (900000, 1),
    }
    __body_fields__ = {"advert_ids": "advertIds"}
    __body_required__ = True

    advert_ids: list[int]
    """Список ID кампаний"""


class GetAdvertConfig(WBMethod[V2GetConfigResponse]):
    """Конфигурационные значения продвижения

    GET /api/advert/v1/config
    """

    __path__ = "/api/advert/v1/config"
    __http_method__ = "GET"
    __returns__ = V2GetConfigResponse
    __scope__ = Scope.PROMOTION
    __host__ = "https://advert-api.wildberries.ru"
    __rate_limits__ = {"all": (600000, 10)}


class GetAdvertDailyLimits(WBMethod[V0GetDailyLimitsResponse]):
    """Получить настройки дневных лимитов кампаний

    GET /api/advert/v0/daily-limits
    """

    __path__ = "/api/advert/v0/daily-limits"
    __http_method__ = "GET"
    __returns__ = V0GetDailyLimitsResponse
    __query_params__ = {"advert_ids": "advertIds"}
    __scope__ = Scope.PROMOTION
    __host__ = "https://advert-api.wildberries.ru"
    __rate_limits__ = {"personal": (60000, 5), "service": (60000, 5)}

    advert_ids: str
    """ID кампаний, максимум 100. Укажите значения через запятую"""


class GetAdvertPositions(WBMethod[V0PositionsResponse]):
    """Позиции карточек товаров в поисковой выдаче

    GET /api/advert/v0/positions
    """

    __path__ = "/api/advert/v0/positions"
    __http_method__ = "GET"
    __returns__ = V0PositionsResponse
    __query_params__ = {
        "advert_ids": "advertIds",
        "nm_ids": "nmIds",
        "begin_date": "beginDate",
        "end_date": "endDate",
    }
    __scope__ = Scope.PROMOTION
    __host__ = "https://advert-api.wildberries.ru"
    __rate_limits__ = {"personal": (6000, 1), "service": (6000, 1)}

    advert_ids: list[int]
    """Список ID рекламных кампаний"""
    begin_date: str
    """Дата начала интервала"""
    end_date: str
    """Дата окончания интервала"""
    nm_ids: list[int] | None = None
    """Артикулы WB"""


class GetAdvertV4Fullstats(WBMethod[V4FullStatsResponse]):
    """Плоская статистика кампаний

    GET /api/advert/v4/fullstats
    """

    __path__ = "/api/advert/v4/fullstats"
    __http_method__ = "GET"
    __returns__ = V4FullStatsResponse
    __query_params__ = {"advert_ids": "advertIds", "begin_date": "beginDate", "end_date": "endDate"}
    __scope__ = Scope.PROMOTION
    __host__ = "https://advert-api.wildberries.ru"
    __rate_limits__ = {
        "personal": (20000, 1),
        "service": (20000, 1),
        "basic_secret": (20000, 1),
        "basic": (3600000, 1),
    }

    advert_ids: list[int]
    """Список ID рекламных кампаний"""
    begin_date: str
    """Дата начала интервала"""
    end_date: str
    """Дата окончания интервала"""


class GetAdverts(WBMethod[list[GetAdvertsResponseItem]]):
    """Список медиакампаний

    GET /adv/v1/adverts
    """

    __path__ = "/adv/v1/adverts"
    __http_method__ = "GET"
    __returns__ = list[GetAdvertsResponseItem]
    __query_params__ = {
        "status": "status",
        "type_": "type",
        "limit": "limit",
        "offset": "offset",
        "order": "order",
        "direction": "direction",
    }
    __scope__ = Scope.PROMOTION
    __host__ = "https://advert-media-api.wildberries.ru"
    __rate_limits__ = {
        "personal": (1000, 10),
        "service": (1000, 10),
        "basic_secret": (1000, 10),
        "basic": (3600000, 1),
    }
    __paginate__ = "offset_query"

    direction: str | None = None
    """Порядок сортировки: - `desc` — от большего к меньшему - `asc` — от меньшего к большему"""
    limit: int | None = None
    """Количество кампаний в ответе"""
    offset: int | None = None
    """Смещение относительно первой медиакампании"""
    order: str | None = None
    """Порядок вывода ответа: - `create` — по времени создания медиакампании - `id` — по ID
    медиакампании
    """
    status: str | None = None
    """Статус медиакампании:   - `1` — черновик   - `2` — модерация   - `3` — отклонена (с
    возможностью вернуть на модерацию)   - `4` — готова к запуску …
    """
    type_: int | None = None
    """Тип медиакампании: - `1` — размещение по дням - `2` — размещение по просмотрам"""


class GetBalance(WBMethod[GetBalanceResponse]):
    """Баланс

    GET /adv/v1/balance
    """

    __path__ = "/adv/v1/balance"
    __http_method__ = "GET"
    __returns__ = GetBalanceResponse
    __scope__ = Scope.PROMOTION
    __host__ = "https://advert-api.wildberries.ru"
    __rate_limits__ = {
        "personal": (5000, 5),
        "service": (5000, 5),
        "basic_secret": (5000, 5),
        "basic": (1800000, 1),
    }


class GetBudget(WBMethod[GetBudgetResponse]):
    """Бюджет кампании

    GET /adv/v1/budget
    """

    __path__ = "/adv/v1/budget"
    __http_method__ = "GET"
    __returns__ = GetBudgetResponse
    __query_params__ = {"id_": "id"}
    __scope__ = Scope.PROMOTION
    __host__ = "https://advert-api.wildberries.ru"
    __sandbox_host__ = "https://advert-api-sandbox.wildberries.ru"
    __rate_limits__ = {
        "personal": (1000, 4),
        "service": (1000, 4),
        "basic_secret": (1000, 4),
        "basic": (900000, 1),
    }

    id_: int
    """ID кампании"""


class GetCalendarPromotions(WBMethod[GetCalendarPromotionsResponse]):
    """Список акций

    GET /api/v1/calendar/promotions
    """

    __path__ = "/api/v1/calendar/promotions"
    __http_method__ = "GET"
    __returns__ = GetCalendarPromotionsResponse
    __query_params__ = {
        "start_date_time": "startDateTime",
        "end_date_time": "endDateTime",
        "all_promo": "allPromo",
        "limit": "limit",
        "offset": "offset",
    }
    __scope__ = Scope.PRICES
    __host__ = "https://dp-calendar-api.wildberries.ru"
    __rate_limits__ = {
        "personal": (3000, 5),
        "service": (3000, 5),
        "basic_secret": (3000, 5),
        "basic": (3600000, 1),
    }
    __paginate__ = "offset_query"
    __items__ = "data"

    all_promo: bool
    """Показать акции:   - `false` — доступные для участия   - `true` — все акции"""
    end_date_time: str
    """Конец периода, формат `YYYY-MM-DDTHH:MM:SSZ`"""
    start_date_time: str
    """Начало периода, формат `YYYY-MM-DDTHH:MM:SSZ`"""
    limit: int | None = None
    """Количество запрашиваемых акций"""
    offset: int | None = None
    """После какого элемента выдавать данные"""


class GetCalendarPromotionsDetails(WBMethod[GetCalendarPromotionsDetailsResponse]):
    """Детальная информация об акциях

    GET /api/v1/calendar/promotions/details
    """

    __path__ = "/api/v1/calendar/promotions/details"
    __http_method__ = "GET"
    __returns__ = GetCalendarPromotionsDetailsResponse
    __query_params__ = {"promotion_ids": "promotionIDs"}
    __scope__ = Scope.PRICES
    __host__ = "https://dp-calendar-api.wildberries.ru"
    __rate_limits__ = {
        "personal": (3000, 5),
        "service": (3000, 5),
        "basic_secret": (3000, 5),
        "basic": (3600000, 1),
    }
    __items__ = "data"

    promotion_ids: list[int]
    """ID акций, по которым нужно вернуть информацию"""


class GetCalendarPromotionsNomenclatures(WBMethod[GetCalendarPromotionsNomenclaturesResponse]):
    """Список товаров для участия в акции

    GET /api/v1/calendar/promotions/nomenclatures
    """

    __path__ = "/api/v1/calendar/promotions/nomenclatures"
    __http_method__ = "GET"
    __returns__ = GetCalendarPromotionsNomenclaturesResponse
    __query_params__ = {
        "promotion_id": "promotionID",
        "in_action": "inAction",
        "limit": "limit",
        "offset": "offset",
    }
    __scope__ = Scope.PRICES
    __host__ = "https://dp-calendar-api.wildberries.ru"
    __rate_limits__ = {"all": (3000, 5)}
    __paginate__ = "offset_query"
    __items__ = "data"

    in_action: bool
    """Участвует в акции:   - `true` — да   - `false` — нет"""
    promotion_id: int
    """ID акции"""
    limit: int | None = None
    """Количество запрашиваемых товаров"""
    offset: int | None = None
    """После какого элемента выдавать данные"""


class GetCount(WBMethod[GetCountResponse]):
    """Количество медиакампаний

    GET /adv/v1/count
    """

    __path__ = "/adv/v1/count"
    __http_method__ = "GET"
    __returns__ = GetCountResponse
    __scope__ = Scope.PROMOTION
    __host__ = "https://advert-media-api.wildberries.ru"
    __rate_limits__ = {
        "personal": (1000, 10),
        "service": (1000, 10),
        "basic_secret": (1000, 10),
        "basic": (3600000, 1),
    }


class GetFullstats(WBMethod[list[FullStatsItem]]):
    """Статистика кампаний

    GET /adv/v3/fullstats
    """

    __path__ = "/adv/v3/fullstats"
    __http_method__ = "GET"
    __returns__ = list[FullStatsItem]
    __query_params__ = {"ids": "ids", "begin_date": "beginDate", "end_date": "endDate"}
    __scope__ = Scope.PROMOTION
    __host__ = "https://advert-api.wildberries.ru"
    __rate_limits__ = {
        "personal": (20000, 1),
        "service": (20000, 1),
        "basic_secret": (20000, 1),
        "basic": (3600000, 1),
    }

    begin_date: str
    """Дата начала интервала"""
    end_date: str
    """Дата окончания интервала"""
    ids: str
    """ID кампаний, максимум 50 значений"""


class GetNormqueryBids(WBMethod[V0GetNormQueryBidsResponse]):
    """Список ставок поисковых кластеров

    POST /adv/v0/normquery/get-bids
    """

    __path__ = "/adv/v0/normquery/get-bids"
    __http_method__ = "POST"
    __returns__ = V0GetNormQueryBidsResponse
    __scope__ = Scope.PROMOTION
    __host__ = "https://advert-api.wildberries.ru"
    __rate_limits__ = {
        "personal": (2000, 10),
        "service": (2000, 10),
        "basic_secret": (2000, 10),
        "basic": (720000, 1),
    }
    __body_fields__ = {"items": "items"}
    __body_required__ = True

    items: list[V0GetNormQueryBidsRequestItem]
    """Не более 100 элементов"""


class GetNormqueryMinus(WBMethod[V0GetNormQueryMinusResponse]):
    """Список минус-фраз кампаний

    POST /adv/v0/normquery/get-minus
    """

    __path__ = "/adv/v0/normquery/get-minus"
    __http_method__ = "POST"
    __returns__ = V0GetNormQueryMinusResponse
    __scope__ = Scope.PROMOTION
    __host__ = "https://advert-api.wildberries.ru"
    __rate_limits__ = {
        "personal": (2000, 10),
        "service": (2000, 10),
        "basic_secret": (2000, 10),
        "basic": (720000, 1),
    }
    __items__ = "items"
    __body_fields__ = {"items": "items"}
    __body_required__ = True

    items: list[V0GetNormQueryMinusRequestItem]
    """Не более 100 элементов"""


class GetNormqueryStatsV0(WBMethod[V0GetNormQueryStatsResponse]):
    """Статистика поисковых кластеров

    POST /adv/v0/normquery/stats
    """

    __path__ = "/adv/v0/normquery/stats"
    __http_method__ = "POST"
    __returns__ = V0GetNormQueryStatsResponse
    __scope__ = Scope.PROMOTION
    __host__ = "https://advert-api.wildberries.ru"
    __rate_limits__ = {
        "personal": (120000, 20),
        "service": (120000, 20),
        "basic_secret": (120000, 20),
        "basic": (720000, 1),
    }
    __body_fields__ = {"from_": "from", "to": "to", "items": "items"}
    __body_required__ = True

    from_: str
    """Дата начала периода"""
    items: list[GetNormqueryStatsItemsItem]
    """Не более 100 элементов"""
    to: str
    """Дата окончания периода"""


class GetNormqueryStatsV1(WBMethod[V1GetNormQueryStatsResponse]):
    """Статистика по поисковым кластерам с детализацией по дням

    POST /adv/v1/normquery/stats
    """

    __path__ = "/adv/v1/normquery/stats"
    __http_method__ = "POST"
    __returns__ = V1GetNormQueryStatsResponse
    __scope__ = Scope.PROMOTION
    __host__ = "https://advert-api.wildberries.ru"
    __rate_limits__ = {
        "personal": (120000, 20),
        "service": (120000, 20),
        "basic_secret": (120000, 20),
        "basic": (1800000, 1),
    }
    __items__ = "items"
    __body_fields__ = {"from_": "from", "to": "to", "items": "items"}
    __body_required__ = True

    from_: str
    """Дата начала периода"""
    items: list[GetNormqueryStatsItemsItem]
    """Не более 100 элементов"""
    to: str
    """Дата окончания периода периода"""


class GetPause(WBMethod[None]):
    """Пауза кампании

    GET /adv/v0/pause
    """

    __path__ = "/adv/v0/pause"
    __http_method__ = "GET"
    __returns__ = None
    __query_params__ = {"id_": "id"}
    __scope__ = Scope.PROMOTION
    __host__ = "https://advert-api.wildberries.ru"
    __rate_limits__ = {
        "personal": (1000, 5),
        "service": (1000, 5),
        "basic_secret": (1000, 5),
        "basic": (720000, 1),
    }

    id_: int
    """ID кампании"""


class GetPayments(WBMethod[list[GetPaymentsResponseItem]]):
    """Получение истории пополнений счёта

    GET /adv/v1/payments
    """

    __path__ = "/adv/v1/payments"
    __http_method__ = "GET"
    __returns__ = list[GetPaymentsResponseItem]
    __query_params__ = {"from_": "from", "to": "to"}
    __scope__ = Scope.PROMOTION
    __host__ = "https://advert-api.wildberries.ru"
    __rate_limits__ = {
        "personal": (5000, 5),
        "service": (5000, 5),
        "basic_secret": (5000, 5),
        "basic": (3600000, 1),
    }

    from_: str | None = None
    """Начало интервала"""
    to: str | None = None
    """Конец интервала. (Минимальный интервал 1 день, максимальный 31)"""


class GetPromotionCount(WBMethod[GetPromotionCountResponse]):
    """Списки кампаний

    GET /adv/v1/promotion/count
    """

    __path__ = "/adv/v1/promotion/count"
    __http_method__ = "GET"
    __returns__ = GetPromotionCountResponse
    __scope__ = Scope.PROMOTION
    __host__ = "https://advert-api.wildberries.ru"
    __rate_limits__ = {
        "personal": (1000, 5),
        "service": (1000, 5),
        "basic_secret": (1000, 5),
        "basic": (900000, 1),
    }


class GetStart(WBMethod[None]):
    """Запуск кампании

    GET /adv/v0/start
    """

    __path__ = "/adv/v0/start"
    __http_method__ = "GET"
    __returns__ = None
    __query_params__ = {"id_": "id"}
    __scope__ = Scope.PROMOTION
    __host__ = "https://advert-api.wildberries.ru"
    __rate_limits__ = {
        "personal": (1000, 5),
        "service": (1000, 5),
        "basic_secret": (1000, 5),
        "basic": (720000, 1),
    }

    id_: int
    """ID кампании"""


class GetStats(WBMethod[list[StatInterval]]):
    """Статистика медиакампаний

    POST /adv/v1/stats
    """

    __path__ = "/adv/v1/stats"
    __http_method__ = "POST"
    __returns__ = list[StatInterval]
    __scope__ = Scope.PROMOTION
    __host__ = "https://advert-media-api.wildberries.ru"
    __rate_limits__ = {
        "personal": (1000, 10),
        "service": (1000, 10),
        "basic_secret": (1000, 10),
        "basic": (3600000, 1),
    }
    __body_required__ = True

    body: list[RequestWithDate] | list[Any] | dict[str, Any]


class GetStop(WBMethod[None]):
    """Завершение кампании

    GET /adv/v0/stop
    """

    __path__ = "/adv/v0/stop"
    __http_method__ = "GET"
    __returns__ = None
    __query_params__ = {"id_": "id"}
    __scope__ = Scope.PROMOTION
    __host__ = "https://advert-api.wildberries.ru"
    __rate_limits__ = {
        "personal": (1000, 5),
        "service": (1000, 5),
        "basic_secret": (1000, 5),
        "basic": (720000, 1),
    }

    id_: int
    """ID кампании"""


class GetSupplierSubjects(WBMethod[list[GetSupplierSubjectsResponseItem]]):
    """Предметы для кампаний

    GET /adv/v1/supplier/subjects
    """

    __path__ = "/adv/v1/supplier/subjects"
    __http_method__ = "GET"
    __returns__ = list[GetSupplierSubjectsResponseItem]
    __query_params__ = {"payment_type": "payment_type"}
    __scope__ = Scope.PROMOTION
    __host__ = "https://advert-api.wildberries.ru"
    __rate_limits__ = {
        "personal": (60000, 5),
        "service": (60000, 5),
        "basic_secret": (60000, 5),
        "basic": (1800000, 1),
    }

    payment_type: str | None = "cpm"
    """Тип оплаты: - `cpm` — за показы - `cpc` — за клик"""


class GetUpd(WBMethod[list[GetUpdResponseItem]]):
    """Получение истории затрат

    GET /adv/v1/upd
    """

    __path__ = "/adv/v1/upd"
    __http_method__ = "GET"
    __returns__ = list[GetUpdResponseItem]
    __query_params__ = {"from_": "from", "to": "to"}
    __scope__ = Scope.PROMOTION
    __host__ = "https://advert-api.wildberries.ru"
    __rate_limits__ = {
        "personal": (5000, 5),
        "service": (5000, 5),
        "basic_secret": (5000, 5),
        "basic": (3600000, 1),
    }

    from_: str
    """Начало интервала"""
    to: str
    """Конец интервала. (Минимальный интервал 1 день, максимальный 31)"""


class SetAdvertDailyLimit(WBMethod[V0PutDailyLimitsResponse]):
    """Настройка дневных лимитов кампаний

    PUT /api/advert/v0/daily-limits
    """

    __path__ = "/api/advert/v0/daily-limits"
    __http_method__ = "PUT"
    __returns__ = V0PutDailyLimitsResponse
    __scope__ = Scope.PROMOTION
    __host__ = "https://advert-api.wildberries.ru"
    __rate_limits__ = {"personal": (60000, 5), "service": (60000, 5)}
    __body_fields__ = {
        "advert_ids": "advertIds",
        "enabled": "enabled",
        "daily_limit": "dailyLimit",
        "carry_over_enabled": "carryOverEnabled",
    }
    __body_required__ = True

    advert_ids: list[int]
    """ID кампаний"""
    enabled: bool
    """Включить лимит:   - `true` — да   - `false` — нет"""
    carry_over_enabled: bool | None = None
    """Переносить неиспользованный остаток лимита на следующий день:   - `true` — да   - `false` —
    нет  Параметр обязателен при `"enabled": true`
    """
    daily_limit: int | None = None
    """Сумма дневного лимита. Параметр обязателен при `"enabled": true`. …"""


class SetAdvertNormqueryBid(WBMethod[V1SetNormQueryBidsResponse]):
    """Установить ставки для поисковых кластеров в валюте профиля продавца

    POST /api/advert/v1/normquery/bids
    """

    __path__ = "/api/advert/v1/normquery/bids"
    __http_method__ = "POST"
    __returns__ = V1SetNormQueryBidsResponse
    __scope__ = Scope.PROMOTION
    __host__ = "https://advert-api.wildberries.ru"
    __rate_limits__ = {"personal": (2000, 4), "service": (2000, 4)}
    __body_fields__ = {"bids": "bids"}
    __body_required__ = True

    bids: list[V1SetNormQueryBidsRequestItem]
    """Не более 100 элементов"""


class SetNormqueryBid(WBMethod[None]):
    """Установить ставки для поисковых кластеров

    POST /adv/v0/normquery/bids
    """

    __path__ = "/adv/v0/normquery/bids"
    __http_method__ = "POST"
    __returns__ = None
    __scope__ = Scope.PROMOTION
    __host__ = "https://advert-api.wildberries.ru"
    __rate_limits__ = {
        "personal": (2000, 4),
        "service": (2000, 4),
        "basic_secret": (2000, 4),
        "basic": (720000, 1),
    }
    __body_fields__ = {"bids": "bids"}
    __body_required__ = True

    bids: list[V0SetNormQueryBidsRequestItem]
    """Не более 100 элементов"""


class UpdateAdvertBid(WBMethod[UpdateAdvertBidResponse]):
    """Изменение ставок в кампаниях

    PATCH /api/advert/v1/bids
    """

    __path__ = "/api/advert/v1/bids"
    __http_method__ = "PATCH"
    __returns__ = UpdateAdvertBidResponse
    __scope__ = Scope.PROMOTION
    __host__ = "https://advert-api.wildberries.ru"
    __rate_limits__ = {
        "personal": (1000, 5),
        "service": (1000, 5),
        "basic_secret": (1000, 5),
        "basic": (1800000, 1),
    }
    __body_fields__ = {"bids": "bids"}
    __body_required__ = True

    bids: list[UpdateAdvertBidBidsItem]
    """Ставки в кампаниях"""


class UpdateAuctionNms(WBMethod[UpdateAuctionNmsResponse]):
    """Изменение списка карточек товаров в кампаниях

    PATCH /adv/v0/auction/nms
    """

    __path__ = "/adv/v0/auction/nms"
    __http_method__ = "PATCH"
    __returns__ = UpdateAuctionNmsResponse
    __scope__ = Scope.PROMOTION
    __host__ = "https://advert-api.wildberries.ru"
    __rate_limits__ = {
        "personal": (1000, 1),
        "service": (1000, 1),
        "basic_secret": (1000, 1),
        "basic": (1800000, 1),
    }
    __body_fields__ = {"nms": "nms"}
    __body_required__ = True

    nms: list[UpdateAuctionNmsNmsItem]
    """Карточки товаров в кампаниях"""


class UpdateAuctionPlacement(WBMethod[None]):
    """Изменение мест размещения в кампаниях с ручной ставкой

    PUT /adv/v0/auction/placements
    """

    __path__ = "/adv/v0/auction/placements"
    __http_method__ = "PUT"
    __returns__ = None
    __scope__ = Scope.PROMOTION
    __host__ = "https://advert-api.wildberries.ru"
    __rate_limits__ = {
        "personal": (1000, 1),
        "service": (1000, 1),
        "basic_secret": (1000, 1),
        "basic": (1800000, 1),
    }
    __body_fields__ = {"placements": "placements"}
    __body_required__ = True

    placements: list[UpdateAuctionPlacementPlacementsItem]
    """Места размещения в кампаниях"""
