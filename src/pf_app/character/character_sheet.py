import pydantic


class AbilityScores(pydantic.BaseModel):
    strength: int = pydantic.Field(ge=1, le=20)
    dexterity: int = pydantic.Field(ge=1, le=20)
    constitution: int = pydantic.Field(ge=1, le=20)
    intelligence: int = pydantic.Field(ge=1, le=20)
    wisdom: int = pydantic.Field(ge=1, le=20)
    charisma: int = pydantic.Field(ge=1, le=20)


class CharacterSheet(pydantic.BaseModel):
    ability_scores: AbilityScores | None = None
