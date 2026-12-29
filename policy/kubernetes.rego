package main

deny[msg] {
    input.kind == "Deployment"
    msg := "Deployment is not allowed"
}

deny contains msg if {
    input.kind == "Deployment"

    container := input.spec.template.spec.containers[_]

    container.securityContext.runAsNonRoot != true

    msg := sprintf(
        "Container %s must run as non-root",
        [container.name]
    )
}

deny contains msg if {
    input.kind == "Deployment"

    container := input.spec.template.spec.containers[_]

    not container.resources.requests.cpu

    msg := sprintf(
        "Container %s must have CPU request",
        [container.name]
    )
}

deny contains msg if {
    input.kind == "Deployment"

    container := input.spec.template.spec.containers[_]

    not container.resources.limits.cpu

    msg := sprintf(
        "Container %s must have CPU limit",
        [container.name]
    )
}

deny contains msg if {
    input.kind == "Deployment"

    container := input.spec.template.spec.containers[_]

    endswith(container.image, ":latest")

    msg := sprintf(
        "Container %s cannot use latest image tag",
        [container.name]
    )
}
