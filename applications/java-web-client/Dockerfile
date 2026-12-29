FROM maven:3.9.11-eclipse-temurin-25 AS build
WORKDIR /src
COPY pom.xml .
COPY src src
RUN mvn -B -ntp package
FROM eclipse-temurin:25-jre
COPY --from=build /src/target/app.jar /app.jar
USER 10001:10001
ENTRYPOINT ["java","-jar","/app.jar"]
