def traduit(angle: float) -> int:
    """
    Convertit un angle en degrés vers l'entrée correspondante
    pour la méthode duty_u16 de la classe servo
    """
    # Limiter l'angle entre 0 et 180
    if angle < 0:
        angle = 0
    elif angle > 180:
        angle = 180

    # Interpolation linéaire entre 1638 (0°) et 8192 (180°)
    MIN = 1638
    MAX = 8192
    duty_value = int(MIN + (angle / 180) * (MAX - MIN))

    return duty_value