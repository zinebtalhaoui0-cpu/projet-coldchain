from django.urls import path
from .api import Dlist, Dhtviews
from .views import dashboard, led_command
from .api import Dlist, Dhtviews, save_incident
from .views import dashboard, led_command, incident_archive, incident_detail
urlpatterns = [
path("list/", Dlist, name="dht-list"),
path("post/", Dhtviews.as_view(), name="dht-create"),
path("dashboard/", dashboard, name="dashboard"),
path("api/led/", led_command, name="led-command"),
path("api/incident/save/", save_incident, name="incident-save"),
    path("incident/archive/", incident_archive, name="incident-archive"),
    path("incident/<int:pk>/", incident_detail, name="incident-detail"),

]