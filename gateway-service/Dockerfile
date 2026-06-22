FROM python:3.10

WORKDIR /app

# Install system deps
RUN apt-get update && apt-get install -y \
    git cmake build-essential libssl-dev python3-dev

# Install liboqs
RUN git clone --depth=1 https://github.com/open-quantum-safe/liboqs.git && \
    cd liboqs && mkdir build && cd build && \
    cmake -DOQS_USE_OPENSSL=OFF .. && \
    make -j4 && make install && ldconfig

# Install Python binding
RUN pip install oqs

# Copy code
COPY gateway-service/ .
COPY shared/ ./shared

RUN pip install --no-cache-dir -r requirements.txt

CMD ["python", "app.py"]