FROM python:3.10-slim

WORKDIR /image_processing
COPY . .

RUN pip install --no-cache-dir scikit-image matplotlib datasets typer[all]

# Execute the Typer app; users can pass subcommands and options, e.g. `docker run pyapp process --limit 9`
ENTRYPOINT ["python", "main.py"]
CMD ["--help"]
