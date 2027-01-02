from src.predictor.predictor import entity_map as em

# Mapa de teste: o DEFAULT_ENTITY_MAP virou genérico (zonas de exemplo);
# estes testes exercitam o comportamento com entidades concretas.
ENTITY_MAP = {
    "rosa": {"camera_id": "rosa", "alias_of": None, "layer": "L2_seguranca",
             "ha_sensor": None, "ha_actuator": "switch.aspersor_rosa",
             "default_duration_sec": 300, "alarm_required": True,
             "modos_ativos": ["armed_home", "armed_away"], "cooldown_sec": 900},
    "acesso_jardim": {"alias_of": "rosa"},
    "portao_entrada": {"camera_id": "portao_entrada", "alias_of": None,
                       "layer": "L1_perimetro", "ha_sensor": None,
                       "ha_actuator": "light.perimetral",
                       "default_duration_sec": 300, "alarm_required": False,
                       "modos_ativos": ["armed_home", "armed_away"],
                       "cooldown_sec": 300},
}


def test_default_map_is_generic_and_alias_resolves():
    # Mapa padrão é genérico (sem entidades de uma instalação concreta)
    assert "rosa" not in em.DEFAULT_ENTITY_MAP
    assert em.DEFAULT_ENTITY_MAP["Entrada"]["alarm_required"] is False
    # Alias resolve para a entidade alvo num mapa configurado
    assert em.resolve_zone("acesso_jardim", ENTITY_MAP)["ha_actuator"] == "switch.aspersor_rosa"


def test_l1_portao_needs_no_alarm():
    entry = em.resolve_zone("portao_entrada", ENTITY_MAP)
    assert entry["alarm_required"] is False
    assert entry["ha_actuator"] == "light.perimetral"


def test_load_entity_map_overrides_default():
    raw = '{"rosa": {"ha_actuator": "switch.outro", "default_duration_sec": 60, "alarm_required": true, "modos_ativos": ["viagem"]}}'
    merged = em.load_entity_map(raw)
    assert merged["rosa"]["ha_actuator"] == "switch.outro"
    assert merged["Entrada"]["alarm_required"] is False  # padrão preservado


def test_config_defaults(monkeypatch):
    import importlib, src.config as cfg
    monkeypatch.delenv("PREDICTOR_ENABLED", raising=False)
    monkeypatch.setenv("PREDICTOR_ENABLED", "false")
    importlib.reload(cfg)
    assert cfg.PREDICTOR_ENABLED is False
    assert cfg.PREDICTOR_HISTORY_DAYS == 7
    assert cfg.PREDICTOR_INTERVAL_SECONDS == 900
    assert cfg.PREDICTION_THRESHOLD == 0.75
    assert cfg.PREDICTOR_DETER_COOLDOWN_SEC == 900
