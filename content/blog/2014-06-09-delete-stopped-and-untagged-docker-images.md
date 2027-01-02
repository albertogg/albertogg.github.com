---
date: 2014-06-09T00:00:00Z
title: Delete stopped & untagged docker images
slug: /delete-stopped-and-untagged-docker-images/
description: |-
  Delete all stopped and untagged (none) Docker images generated from building
  multiple times images.
categories:
  - Development
tags:
  - Docker
  - CLI
---

> **Warning:** These commands can disrupt real workloads. The first command targets every container on the current Docker daemon and can stop all running containers. The second also targets every container and can remove any that aren’t running, along with their writable layers. The image command matches rows whose repository starts with `<none>` (not the tag column); removing those images can leave later deployments without a local copy.
>
> Review targets first with `docker ps -a` and `docker images`. If you only intend to clean up specific containers or images, pass their IDs explicitly.

If you want or need first stop the containers

    $ docker stop $(docker ps -a -q)

Delete all stopped containers

    $ docker rm $(docker ps -a -q)

Delete all untagged images (TAG: `<none>`)

    $ docker rmi $(docker images | awk '/^<none>/ { print $3 }')
