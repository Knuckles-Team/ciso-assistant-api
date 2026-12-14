"""The served client: the generated client plus the link keys of the control evidence link."""

from __future__ import annotations

from ciso_assistant_api.api_client import Api as GeneratedApi
from ciso_assistant_api.ciso_assistant_models import Response
from ciso_assistant_api.link_keys import with_control_keys


class Api(GeneratedApi):
    """Composite CISO Assistant API client whose assessment list carries control keys."""

    __slots__ = ()

    def api_compliance_assessments_list(self, **kwargs) -> Response:
        """Every compliance assessment, each with its framework and reference control key."""
        response = super().api_compliance_assessments_list(**kwargs)
        return response.model_copy(update={"data": with_control_keys(response.data)})
