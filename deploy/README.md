# Deploy (Docker Compose)

Runs PostgreSQL, the API and the web frontend together.

Folder layout expected (the frontend repo next to this one):

```
MedPoint/        this repo
medpoint-ui/     https://github.com/khushnudbekholbutaev/medpoint-ui
```

Start (from `MedPoint/deploy`):

```bash
docker compose up -d --build
```

- Website: `http://<server>:3001`
- API: `http://<server>:8081`

`NEXT_PUBLIC_API_URL` in `docker-compose.yml` is baked into the frontend at build time.
Change it to your server's address and rebuild the `ui` service.

The admin account is created on first start from the `Admin__*` variables in
`docker-compose.yml` (default phone `+998900000000`, password `Admin123!`; change it).
All containers restart automatically after a reboot.

## Demo data

`seed/` fills the database with sample catalogs, categories, 40 medicines, banners,
favourites, carts, orders and payments (in English).

1. Register a few customers through the site or `POST /api/User` (their passwords are hashed by the API).
2. Copy the pictures into the API container and load the SQL:

```bash
docker cp seed/images/demo medpoint.api:/app/wwwroot/images/
docker exec -i medpoint.db psql -U medpoint -d medpointdb < seed/seed.sql
```

The script wipes catalogs, medicines, banners, orders, carts and favourites first; users are kept.
Favourites, carts and orders are generated for every existing customer.
`seed/gen.py` regenerates `seed.sql` and the medicine pictures (data is in `seed/en_data.py`).
