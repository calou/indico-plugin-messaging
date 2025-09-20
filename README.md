
# Setup

Clone `indico-containers`

```
```bash
git clone ...
```


Modify `indico-prod/docker-compose.yml` 

``` yaml
    volumes:
      - '../plugins/:/plugins'
      - 'archive:/opt/indico/archive' # file storage
      - 'customization:/opt/indico/custom'
      - 'static-files:/opt/indico/static-shared'
      - 'indico-logs:/opt/indico/log' # logs
      - type: bind
        source: ${INDICO_CONFIG}
        target: /opt/indico/etc/indico.conf
        read_only: false
```

Change access right 

``` bash
chmod 777 indico-prod/indico.conf
```

Mount the plugin repository

TODO

Start the containers 

``` bash
docker compose up
```

Log into the indico-celery containers

``` bash
docker compose exec -ti indico-celery bash
```

Inside the container:
``` bash
source .venv/bin/activate
pip install -e /plugin/indico_messaging
```

Check that the plugin is installed 

``` bash
.local/bin/indico setup list-plugins
```

Modify the list of plugins in indico.conf

``` bash
vim etc/indico.conf
```
TODO 

