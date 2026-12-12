"""The refusal constants shared by the contract modules."""

from scion_sdk.surface_contracts import Refusal

_DENIED = Refusal("ACCESS_DENIED", "the credential lacks access to the operation")
_MISSING = Refusal("NOT_FOUND", "the requested record does not exist")
