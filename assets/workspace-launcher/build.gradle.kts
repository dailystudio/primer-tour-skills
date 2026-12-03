plugins {
    id("com.android.application")
}

val defaultWorkspace = if (rootProject == project) "workspace.json"
    else "../workspace/deliverables/mentor-falling-box/mentor-falling-box.json"
val workspaceName = providers.gradleProperty("primerWorkspaceJson")
    .orElse(defaultWorkspace)
val workspaceJson = workspaceName.map { rootProject.file(it) }
val defaultEditable = providers.gradleProperty("primerWorkspaceEditable")
    .map(String::toBooleanStrict).orElse(false)
val launcherId = providers.gradleProperty("primerWorkspaceApplicationId")
    .orElse("com.pico.spatial.primertour.workspacelauncher")
    .map { id ->
        require(id != "com.pico.spatial.primertour") { "Use a launcher application ID distinct from PrimerTour" }
        id
    }
val launcherLabel = providers.gradleProperty("primerWorkspaceName").orElse("Primer Workspace Launcher")
val workspaceAssets = layout.buildDirectory.dir("generated/workspace-assets")

val packageWorkspace by tasks.registering {
    inputs.file(workspaceJson)
    outputs.dir(workspaceAssets)
    doLast {
        val source = workspaceJson.get()
        require(source.length() in 1..48L * 1024) { "The workspace JSON must be 1–48 KiB" }
        source.copyTo(workspaceAssets.get().file("workspace.json").asFile, overwrite = true)
    }
}

android {
    namespace = "com.pico.spatial.primertour.workspacelauncher"
    compileSdk = 35

    defaultConfig {
        applicationId = launcherId.get()
        minSdk = 35
        targetSdk = 35
        versionCode = 1
        versionName = "1.0"
        buildConfigField("boolean", "WORKSPACE_EDITABLE", defaultEditable.get().toString())
        manifestPlaceholders["launcherLabel"] = launcherLabel.get()
    }
    buildFeatures { buildConfig = true }
    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_11
        targetCompatibility = JavaVersion.VERSION_11
    }
    sourceSets.getByName("main").assets.srcDir(workspaceAssets)
}

tasks.named("preBuild") { dependsOn(packageWorkspace) }
