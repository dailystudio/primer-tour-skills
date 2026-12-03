pluginManagement {
    repositories {
        providers.gradleProperty("primerGradleMirror").orNull?.let { mirror -> maven { url = uri(mirror) } }
        google()
        mavenCentral()
        gradlePluginPortal()
    }
    plugins {
        id("com.android.application") version "8.13.2"
    }
}

dependencyResolutionManagement {
    repositoriesMode.set(RepositoriesMode.FAIL_ON_PROJECT_REPOS)
    repositories {
        providers.gradleProperty("primerGradleMirror").orNull?.let { mirror -> maven { url = uri(mirror) } }
        google()
        mavenCentral()
    }
}

rootProject.name = "workspace-launcher"
