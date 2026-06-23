# whichos

Identifica el sistema operativo de un host remoto a partir del valor **TTL** que
devuelve un `ping`. Es una técnica clásica de fingerprinting pasivo: cada familia
de sistemas operativos usa un TTL inicial por defecto distinto, así que con un
solo paquete ICMP se puede inferir el SO probable.

## ¿Cómo funciona?

El script envía un `ping -c 1` al host, extrae el TTL de la respuesta y lo
clasifica según rangos:

| Rango de TTL | Sistema operativo probable |
|--------------|----------------------------|
| 0 – 64       | Linux / Unix               |
| 65 – 128     | Windows                    |
| 129 +        | Solaris / AIX              |

> **Nota:** el TTL puede verse alterado por los saltos de red intermedios y por
> firewalls, por lo que el resultado es una estimación, no una certeza.

## Requisitos

- Python 3
- `ping` disponible en el sistema (Linux/Unix)

## Uso

```bash
python3 whichos.py <IP-address>
```

### Ejemplo

```bash
python3 whichos.py 192.168.1.1
```

Salida:

```
192.168.1.1 -> Linux
```

Si no se pasa una dirección, el script muestra la ayuda de uso.

## Aviso legal

Esta herramienta es para fines educativos y de pruebas autorizadas. Úsala solo
contra sistemas que tengas permiso para analizar.

## Licencia

Distribuido bajo la licencia MIT. Consulta el archivo [LICENSE](LICENSE).
